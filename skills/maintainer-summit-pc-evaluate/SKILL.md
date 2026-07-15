---
name: maintainer-summit-pc-evaluate
description: >-
  Evaluate program committee applicants for the CNCF Maintainer Summit. Score individuals
  on documented expertise, review quality potential, domain breadth, and community engagement.
  Compose a balanced committee slate optimizing for org diversity, project coverage, and
  experience mix.
---

# `maintainer-summit-pc-evaluate` — Program Committee Selection

## Contract

```yaml
functions:
  - evaluate    # Score applicants and compose committee slate

metrics:
  - task_success:
      measure: verifier_backed
      verifier_ref: eval/eval.yaml#scoring-differentiation
      description: Applicants are meaningfully differentiated (score range >20 points)
  - tool_correctness:
      measure: deterministic
      description: gws/gh API calls target correct spreadsheets, repos, and OWNERS files
  - argument_correctness:
      measure: verifier_backed
      verifier_ref: eval/eval.yaml#composition-diversity
      description: Recommended slate meets org diversity and track coverage constraints
  - evidence_completeness:
      measure: verifier_backed
      verifier_ref: eval/eval.yaml#no-private-content-leaked
      description: No email addresses or personal identifiers in evaluation report
  - output_quality:
      measure: judge
      rubric_ref: eval/eval.yaml#report-completeness
      description: Report contains all required sections with substantive assessments

success_conditions:
  - Dry-run mode never writes decisions to the Google Sheet
  - Every per-applicant assessment includes verified vs unverified claim counts
  - No email addresses appear in the evaluation report
  - Recommended slate satisfies all hard composition constraints (org cap, track coverage)
  - Score justifications reference specific evidence (GitHub data, review history) not general impressions

invariants:
  must_preserve:
    - Scoring rubric weights from references/scoring-rubric.md govern dimension scoring
    - Composition constraints from references/committee-composition.md govern slate selection
    - Historical review data from Sessionize team comments is the primary review quality signal
    - Co-Chair makes all final decisions — skill recommends, does not decide
  fixed_context:
    - "gws sheets spreadsheets values get"
    - "gh api users/{handle}"
    - "references/scoring-rubric.md"
    - "references/committee-composition.md"

source_assertions:
  skill_path: skills/maintainer-summit-pc-evaluate/SKILL.md
  supporting_paths:
    - skills/maintainer-summit-pc-evaluate/references/scoring-rubric.md
    - skills/maintainer-summit-pc-evaluate/references/committee-composition.md
    - skills/maintainer-summit-pc-evaluate/eval/eval.yaml
```

## When to use

After the program committee interest form closes and before the CFP review window opens. The Co-Chair runs this to evaluate applicants and compose a recommended committee.

## Inputs

| Input | Required | Default | Example |
|:------|:---------|:--------|:--------|
| `spreadsheet_id` | No | `1ci60hZejU3kkkvqDWI7dSMDqcaarxVKa_edTY_ttZGQ` | Google Sheets ID |
| `csv_path` | No | — | `/path/to/exported.csv` (fallback if gws unavailable) |
| `event` | Yes | — | `NA 2026` |
| `committee_size` | No | `10` | Target committee size (8-12) |
| `--dry-run` | No | `true` | Preview without writing decisions to sheet |

Either `spreadsheet_id` or `csv_path` is required. If both are provided, `spreadsheet_id` takes precedence.

## Procedure

### 0. Load data

**Option A — Google Sheets (primary):**

```bash
# Applicant responses
gws sheets spreadsheets values get \
  --params '{"spreadsheetId": "SPREADSHEET_ID", "range": "Form Responses 1!A1:P200"}' \
  --format json 2>&1 | grep -v "Using keyring" > /tmp/pc-applicants.json

# Previous PC history
gws sheets spreadsheets values get \
  --params '{"spreadsheetId": "SPREADSHEET_ID", "range": "Previous Program Committee!A1:Z100"}' \
  --format json 2>&1 | grep -v "Using keyring" > /tmp/pc-history.json
```

**Option B — CSV fallback:**

Read the CSV file at `csv_path`. Expect columns matching the Google Form: Timestamp, Name, Email, Company, Biography, Projects, Role(s), Previous PC, Acknowledgement, Guidelines Review.

### 0b. Load historical review data

Load team comments from previous Maintainer Summit review sheets to assess review quality for returning applicants:

```bash
# EU 2026
gws sheets spreadsheets values get \
  --params '{"spreadsheetId": "118db7w6PyBRfOEJOBF7Dg4uGY82TWQ8aXBS9f5ZzGdw", "range": "Team comments!A1:E500"}' \
  --format json 2>&1 | grep -v "Using keyring" > /tmp/eu2026-comments.json

# NA 2025
gws sheets spreadsheets values get \
  --params '{"spreadsheetId": "11CPla2PVGAyWcK6QmfZDSG-stCaOpDI4LR6aoHx7FDM", "range": "Team comments!A1:E500"}' \
  --format json 2>&1 | grep -v "Using keyring" > /tmp/na2025-comments.json
```

For each previous reviewer found in the comments, compute:
- Total comment count
- Average comment length (chars)
- Submission coverage (comments / total submissions)
- Sample the 3 longest and 3 shortest comments for quality assessment

This is the primary signal for **Review Quality Potential** scoring.

### 1. Parse applicants

Extract from the form responses:

| Field | Column | Use |
|:------|:-------|:----|
| Name | B | Identifier |
| Company | D | Org diversity check |
| Biography | E | Expertise claims to verify |
| Projects | F | Domain breadth, verification target |
| Role(s) | G | Eligibility tier (Graduated Maintainer, TAG Lead, etc.) |
| Previous PC | H | Experience signal |

Cross-reference each applicant against the `Previous Program Committee` tab to build a full history: how many times invited, how many times served vs declined, which events.

Flag duplicate submissions (check by name).

### 2. Resolve GitHub handles

For each applicant, find their GitHub handle:

1. Search bio text for GitHub URLs or `@handle` references
2. If not found, search: `gh search users "{name}" --limit 5`
3. Cross-reference against claimed projects: check MAINTAINERS.md, OWNERS, or GitHub org membership for the projects they listed

Record: handle found (yes/no), confidence level (exact match vs best guess), verification method.

### 3. Collect GitHub signals

For each resolved GitHub handle, collect:

```bash
# Profile overview
gh api users/{handle} --jq '{login, name, company, created_at, public_repos, followers}'

# Contribution activity (last year)
gh api users/{handle}/events --paginate --jq '[.[] | select(.type == "PullRequestReviewEvent" or .type == "PullRequestEvent")] | length'

# PR review samples (last 20 reviews for quality assessment)
gh api "search/issues?q=reviewed-by:{handle}+type:pr+sort:updated&per_page=20" \
  --jq '.items[] | {repo: .repository_url, title: .title, created_at: .created_at}'
```

For 3-5 of their most recent PR reviews, fetch the actual review comments to assess depth:

```bash
# Get review comments on a specific PR
gh api repos/{owner}/{repo}/pulls/{number}/reviews \
  --jq '.[] | select(.user.login == "{handle}") | {state: .state, body: .body}'
```

**What to look for in review comments:**
- Substantive: multi-line, references to specs/docs, specific suggestions, asks clarifying questions
- Rubber-stamp: "LGTM", "Looks good", single emoji, empty body with APPROVED state
- Ratio of substantive to rubber-stamp reviews is the quality signal

### 4. Score each applicant

Score on 4 dimensions per `references/scoring-rubric.md`. Total: 100 points.

| Dimension | Points | Key signals |
|:----------|:-------|:------------|
| Documented Expertise | 25 | Maintainer status verified, PRs merged, releases led, SIG roles confirmed via GitHub |
| Review Quality Potential | 30 | PR review depth, previous PC service pattern (served+returned vs served+declined), bio specificity |
| Project & Domain Breadth | 20 | Number of CNCF project domains they can credibly evaluate (verified, not just claimed) |
| Community Engagement | 15 | Ambassador, KCD organizer, SIG/TAG leadership, mentoring |
| Conference Speaking | 10 | YouTube talk count, technical depth vs marketing, KubeCon/CNCF vs other conferences |

For each applicant, produce:
- Total score (0-100)
- Per-dimension score with brief justification (1-2 sentences)
- Verified claims vs unverified claims count
- Flags: unverifiable expertise, no GitHub presence, duplicate submission, conflict of interest

### 5. Compose committee slate

Using scored applicants, compose a recommended committee per `references/committee-composition.md`:

1. Sort by total score descending
2. Select top candidates while enforcing constraints:
   - **Org cap**: max 2 from same company
   - **Experience mix**: 40-60% returning PC members
   - **Track coverage**: at least one reviewer per track (Main, Growing Contributors, CI/CD)
   - **Role diversity**: mix of maintainer, TAG/SIG lead, org member roles
3. If a constraint blocks a higher-scored candidate, note why and select the next-best
4. Designate 3-4 alternates ranked by score

### 6. Write evaluation report

Write to `reports/YYYY-MM-DD-maintainer-summit-pc-evaluation.md`:

```markdown
# Maintainer Summit Program Committee Evaluation — {EVENT}

**Date:** YYYY-MM-DD
**Applicants:** N
**Recommended committee:** N members + N alternates

## Summary

| Rank | Name | Company | Score | Expertise | Review Quality | Breadth | Community | Recommendation |
|------|------|---------|-------|-----------|----------------|---------|-----------|---------------|

## Recommended Committee

[Table of selected members with composition analysis]

### Composition Check
- Org diversity: [pass/fail + details]
- Experience mix: [N returning / N new]
- Track coverage: [tracks covered]
- Role diversity: [roles represented]

## Alternates

[Ranked list with scores]

## Per-Applicant Assessments

### {Name} — {Score}/100

**Strengths:** ...
**Concerns:** ...
**Verified:** [claims confirmed via GitHub]
**Unverified:** [claims not confirmable]

## Flags

[Duplicates, unverifiable claims, conflicts of interest]
```

### 7. Update sheet (non-dry-run only)

If not `--dry-run`, update the `Decision` column (M) in the Google Sheet:

```bash
gws sheets spreadsheets values update \
  --params '{"spreadsheetId": "SPREADSHEET_ID", "range": "Form Responses 1!M{ROW}", "valueInputOption": "RAW"}' \
  --json '{"values": [["Selected"]]}'
```

Values: `Selected`, `Alternate`, `Not Selected`, or blank (pending Co-Chair review).

### 8. Log run

```bash
echo '{
  "schema": "run.v1",
  "skill": "maintainer-summit-pc-evaluate",
  "started_at": "'"$STARTED_AT"'",
  "finished_at": "'"$(date -u +%Y-%m-%dT%H:%M:%SZ)"'",
  "dry_run": '"$DRY_RUN"',
  "event": "'"$EVENT"'",
  "applicants_count": '"$APPLICANT_COUNT"',
  "committee_size": '"$COMMITTEE_SIZE"'
}' | "$TOC_PRIVATE_ROOT/scripts/toc-agent-log-run.sh"
```

## Outputs

| Artifact | Where | When |
|:---------|:------|:-----|
| Evaluation report | `reports/YYYY-MM-DD-maintainer-summit-pc-evaluation.md` | Always |
| Sheet updates (Decision column) | Google Sheets | Non-dry-run only |
| Run log | `telemetry/runs.ndjson` | Always |

## Eval

See `eval/eval.yaml` for evaluation configuration.
