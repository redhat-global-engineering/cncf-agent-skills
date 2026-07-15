---
name: tag-liaison
description: >-
  Surface recurring DD findings as TAG initiative proposals. Run after a DD merges (post-vote)
  to extract actionable findings, match them to TAG charters, and open initiative issues on cncf/toc.
  Also generates TAG health reports from initiative activity.
disable-model-invocation: true
---

# `tag-liaison` — DD Findings → TAG Initiatives

## Contract

```yaml
functions:
  - analyze    # Extract and classify findings from DD reports
  - execute    # Open initiative issues on cncf/toc

metrics:
  - task_success:
      measure: verifier_backed
      verifier_ref: eval/eval.yaml#findings-extracted
      description: At least one actionable finding extracted and routed per DD
  - tool_correctness:
      measure: deterministic
      description: gh issue create targets correct repo, labels, and template fields
  - argument_correctness:
      measure: verifier_backed
      verifier_ref: eval/eval.yaml#initiative-body-completeness
      description: Initiative body contains all required initiative.yml fields
  - evidence_completeness:
      measure: judge
      rubric_ref: eval/eval.yaml#tag-routing-accuracy
      description: Findings routed to correct TAG per charter mapping
  - output_quality:
      measure: judge
      rubric_ref: eval/eval.yaml#tag-routing-accuracy
      description: Initiative descriptions accurately summarize recurring DD themes

success_conditions:
  - Dry-run mode never creates GitHub issues or posts comments
  - Every draft initiative body includes Name, Short description, Responsible group,
    Initiative description, and Deliverables
  - No private content (adopter names, toc-private issue bodies, email addresses) in outputs
  - Duplicate initiatives are detected and skipped

invariants:
  must_preserve:
    - Initiative issue template field names match cncf/toc initiative.yml
    - TAG charter mapping from reference.md governs routing decisions
    - Recurring theme threshold of 5+ DDs before triggering full pipeline
  fixed_context:
    - "gh api repos/cncf/toc/pulls/{dd_pr}"
    - "gh search issues '[Initiative]' --repo cncf/toc --label kind/initiative"
    - "skills/tag-liaison/reference.md"
    - "skills/shared/guardrails.md"

source_assertions:
  skill_path: skills/tag-liaison/SKILL.md
  supporting_paths:
    - skills/tag-liaison/reference.md
    - skills/tag-liaison/eval/eval.yaml
    - skills/shared/guardrails.md
    - skills/shared/config.md
```

## When to run

| Trigger | Mode | Cadence |
| :--- | :--- | :--- |
| DD merges (post-vote) | `surface` | Per DD — run once after each DD PR merges on cncf/toc |
| TAG health check | `health-report` | Monthly — run at the start of each month to produce a per-TAG initiative summary |
| Periodic triage | `surface` (batch) | Quarterly — scan the last quarter's merged DDs for missed findings |

### Automation

**Primary trigger:** A GitHub Actions workflow on `cncf/toc` fires on DD PR merge (`pull_request` closed + merged + `kind/dd` label). The workflow dispatches to the skill via `claude-code --skill tag-liaison`. See `scripts/tag-liaison-workflow.yml`.

**Fallback:** The skill is also manually invocable via `@tag-liaison` in any supported agent (Claude Code, OpenCode, Cursor) for reruns, dry-run previews, batch catchup, or health reports.

**Monthly health reports** are triggered by a scheduled workflow (`cron: '0 9 1 * *'`) or manually by the TOC chair.

## When to use

- **After a DD merges** (post-vote): extract findings and open initiative issues routed to relevant TAGs
- **On-demand**: generate a TAG health report summarizing initiative activity across all TAGs
- **Periodic review**: scan open initiatives for staleness, missing TAG labels, or duplicate coverage

## Inputs

| Input | Required | Default | Example |
| :--- | :--- | :--- | :--- |
| `dd_pr` | Yes (surface mode) | — | `2198` (cncf/toc PR number) |
| `mode` | No | `surface` | `surface` or `health-report` |
| `--dry-run` | No | `false` | Preview without opening issues |

## Repos and paths

| Repo | Remote | Use |
| :--- | :--- | :--- |
| `cncf/toc` | `upstream` (fetch) / `origin` (push) | DD PRs, initiative issues, initiative template |
| `cncf/toc-private` | `upstream` (fetch) / `origin` (push) | Checklist issues, skill telemetry |

| Path | Contents |
| :--- | :--- |
| `skills/tag-liaison/reference.md` | TAG charter mapping, finding patterns, templates |
| `skills/shared/guardrails.md` | Fork-first, privacy, dry-run rules |
| `skills/shared/config.md` | Environment variables, remotes |

## Procedure — Surface Mode

### 0. Load guardrails and config

Read `skills/shared/guardrails.md` and `skills/shared/config.md`. Confirm env vars are set:

```bash
echo "TOC_PRIVATE_ROOT=$TOC_PRIVATE_ROOT"
echo "CNCF_TOC_ROOT=$CNCF_TOC_ROOT"
echo "GITHUB_USER=$GITHUB_USER"
```

**Stop** if any are unset.

### 1. Fetch the merged DD PR

```bash
gh pr view "$DD_PR" -R cncf/toc --json number,title,body,mergedAt,files,labels \
  --jq '{number, title, merged: .mergedAt, labels: [.labels[].name], files: [.files[].path]}'
```

**Stop** if the PR is not merged or does not have a `kind/dd` label.

Record the project name and DD level (incubation/graduation) from the PR title.

### 2. Extract findings from the DD body

Parse the DD PR body for actionable findings. Look for these sections (see `reference.md` for patterns):

- **Non-blocking recommendations** — items the DD suggests but does not require before vote
- **Suggested items** — criteria marked "Suggested" that the project did not meet
- **Areas for improvement** — from governance review sections
- **Must-fix items** — already required of the project, but patterns that recur across DDs indicate the checklist may need updating

For each finding, extract:
- **Theme**: one-line description (e.g., "Public roadmap documentation")
- **Severity**: must-fix | recommended | suggested
- **Source section**: which DD section it came from
- **Quote**: the relevant text from the DD

### 3. Classify findings against TAG charters

Load the TAG charter mapping from `reference.md`. For each finding, determine:
- **Responsible TAG(s)**: which TAG's charter covers this domain
- **Subproject**: if applicable (e.g., Project Reviews)
- **Cross-cutting**: whether multiple TAGs should be involved

Findings that don't map to any TAG charter are logged but not routed.

### 4. Check for recurring themes

Query open initiative issues to find existing coverage:

```bash
gh search issues "[Initiative]" --repo cncf/toc --label "kind/initiative" --state open \
  --json number,title,labels --limit 50
```

For each finding, check:
- **Exact match**: an open initiative already covers this exact theme → skip, note in summary
- **Related**: a similar initiative exists → link in the new initiative body
- **Novel**: no existing coverage → proceed to draft

Also query the DD corpus for recurrence count:

```bash
# Count how many merged DDs contain this theme
gh pr list -R cncf/toc --state merged --label "kind/dd" --limit 100 --json number,title \
  --jq '.[].number' | while read pr; do
  gh pr view "$pr" -R cncf/toc --json body --jq '.body' 2>/dev/null | \
    grep -qi "$THEME" && echo "$pr"
done | wc -l
```

Record the recurrence count. Themes appearing in 5+ DDs trigger the recurring finding pipeline (see `reference.md`).

### 5. Draft initiative issues

For each routable finding, create a draft initiative issue body using the template in `reference.md`. The body must include all fields from the `cncf/toc` initiative issue template (`initiative.yml`):

- **Name**: concise initiative title
- **Short description**: one-line TL;DR
- **Responsible group**: TAG name(s) from step 3
- **Subproject**: if applicable
- **Primary contact**: TAG lead (from `reference.md` contact list) or `TBD`
- **Initiative description**: scope, timeline, background (including DD recurrence data)
- **Deliverables / exit criteria**: specific outputs (guidance doc, template, DD checklist item)
- **Tracking document**: `https://notes.cncf.io/` placeholder

Save each draft to `initiative-drafts/<slug>.md` in the working directory.

### 6. Open initiative issues (or preview in dry-run)

If `--dry-run`:
- Print each draft to stdout with a header showing the target TAG
- **Do not** create any GitHub issues
- **Do not** post any comments

If not dry-run:

```bash
gh issue create -R cncf/toc \
  --title "[Initiative]: $INITIATIVE_TITLE" \
  --body-file "initiative-drafts/$SLUG.md" \
  --label "kind/initiative" \
  --label "init/not-started" \
  --label "tag/$TAG_SLUG"
```

**Labels to apply** (all must exist on `cncf/toc`):

| Label | Purpose | Always? |
| :--- | :--- | :--- |
| `kind/initiative` | Initiative issue type | Yes |
| `init/not-started` | Initial status | Yes |
| `tag/security-and-compliance` | Route to TAG Security | If applicable |
| `tag/developer-experience` | Route to TAG DevEx | If applicable |
| `tag/operational-resilience` | Route to TAG Ops Resilience | If applicable |
| `tag/infrastructure` | Route to TAG Infrastructure | If applicable |
| `tag/workloads-foundation` | Route to TAG Workloads | If applicable |

Apply one or more `tag/*` labels based on the routing from step 3. Findings routed to Project Reviews only (no TAG) get `kind/initiative` and `init/not-started` but no `tag/*` label.

Record each created issue number.

### 7. Comment on the DD PR

Post a summary comment on the original DD PR listing initiatives opened:

```bash
gh pr comment "$DD_PR" -R cncf/toc --body-file summary-comment.md
```

Use the comment template from `reference.md`. Include:
- Number of findings extracted
- Number of initiatives opened (with links)
- Number of findings skipped (already covered by existing initiatives)
- Number of findings not routable (no TAG match)

In dry-run mode, print the comment to stdout instead.

### 8. Log run

```bash
echo '{
  "schema": "run.v1",
  "skill": "tag-liaison",
  "started_at": "'"$STARTED_AT"'",
  "finished_at": "'"$(date -u +%Y-%m-%dT%H:%M:%SZ)"'",
  "dry_run": '"$DRY_RUN"',
  "application": "cncf/toc#'"$DD_PR"'",
  "mode": "surface",
  "findings_count": '"$FINDINGS_COUNT"',
  "initiatives_opened": '"$INITIATIVES_OPENED"'
}' | "$TOC_PRIVATE_ROOT/scripts/toc-agent-log-run.sh"
```

## Procedure — Health Report Mode

Run with `mode: health-report` (no `dd_pr` required).

### 1. Scan all open initiatives

```bash
gh search issues "[Initiative]" --repo cncf/toc --label "kind/initiative" --state open \
  --json number,title,labels,createdAt,updatedAt,assignees --limit 100
```

### 2. Classify by TAG and status

For each initiative, determine:
- **TAG**: from `tag/*` labels
- **Age**: days since creation
- **Activity**: days since last update
- **Assigned**: whether anyone is assigned
- **Board status**: check the [Initiative Progress Tracking Board](https://github.com/orgs/cncf/projects/65/views/2)

### 3. Generate health report

Produce a markdown report grouped by TAG:

```markdown
# TAG Initiative Health Report — YYYY-MM-DD

## Summary
- **Total open**: N
- **Active (updated <30d)**: N
- **Stale (no update >90d)**: N
- **Unassigned**: N
- **Missing TAG label**: N

## By TAG

### TAG Security and Compliance (N initiatives)
| # | Title | Origin | Age | Last Activity | Assigned | Status |
|---|---|---|---|---|---|---|

### TAG Developer Experience (N initiatives)
...
```

Save to `$TOC_PRIVATE_ROOT/reports/YYYY-MM-DD-tag-initiative-health.md`.

### 4. Open toc-private tracking issues per group

For each TAG, TCG, and subproject that has open initiatives, open (or update) a tracking issue on `cncf/toc-private` assigned to the TOC liaison(s) for that group.

Look up liaisons from `reference.md` (TOC-TAG liaison mapping). Fetch current assignments at runtime from `tags/tag-*/README.md` on `cncf/toc` to catch changes.

```bash
gh issue create -R cncf/toc-private \
  --title "[TAG Health] $TAG_NAME — $DATE initiative status" \
  --body-file "health-issues/$TAG_SLUG.md" \
  --assignee "$LIAISON_1,$LIAISON_2"
```

Each issue body includes:
- Summary stats for that group (total, active, stale, unassigned)
- Table of initiatives with links, age, last activity, assigned status
- Recommended actions (stale items to close, duplicates to consolidate, unassigned items to triage)
- Link to the full health report

Before creating, check for an existing open `[TAG Health]` issue for the same group on `cncf/toc-private`. If one exists and is less than 30 days old, **comment** on it with the updated stats instead of opening a new one.

```bash
existing=$(gh search issues "[TAG Health] $TAG_NAME" --repo cncf/toc-private --state open \
  --json number --jq '.[0].number' 2>/dev/null)
if [ -n "$existing" ]; then
  gh issue comment "$existing" -R cncf/toc-private --body-file "health-issues/$TAG_SLUG.md"
else
  gh issue create -R cncf/toc-private ...
fi
```

### 5. Log run

Same as surface mode but with `"mode": "health-report"`.

## Outputs

| Artifact | Where | Mode |
| :--- | :--- | :--- |
| Draft initiative bodies | `initiative-drafts/*.md` (working dir) | surface |
| Initiative issues | `cncf/toc` issues with `kind/initiative` label | surface (non-dry-run) |
| Summary comment | Comment on DD PR | surface (non-dry-run) |
| Health report | `$TOC_PRIVATE_ROOT/reports/YYYY-MM-DD-tag-initiative-health.md` | health-report |
| TAG/group tracking issues | `cncf/toc-private` issues assigned to liaisons | health-report |
| Run log | `telemetry/runs.ndjson` via `toc-agent-log-run.sh` | both |

## Eval

See `eval/eval.yaml` for the evaluation configuration. Two test cases:
- `charter-review`: verifies finding extraction and TAG routing from a real merged DD
- `health-report`: verifies health report generation from live initiative data
