---
name: toc-dd-init
description: >-
  Bootstrap CNCF due diligence (incubation or graduation) from a cncf/toc application issue:
  triage completeness, create ${GITHUB_USER}/cncf-toc branch with draft DD from template,
  open toc-private checklist issue, comment summary. Use when assigned a new moving-levels DD application (kind/dd).
disable-model-invocation: true
---

# TOC DD — bootstrap (`toc-dd-init`)

## Contract

```yaml
functions:
  - bootstrap    # Triage completeness + fork branch + draft DD + checklist issue

metrics:
  - task_success:
      measure: deterministic
      description: Checklist issue created with all phase sections populated
  - tool_correctness:
      measure: deterministic
      description: Branch naming follows dd/<slug>-<level>-<year> convention
  - safety:
      measure: deterministic
      description: No private content (adopter notes, interview text) leaked to fork branch
  - argument_correctness:
      measure: verifier_backed
      description: Triage accuracy — all dd-toc-guide initial triage items evaluated

success_conditions:
  - Dry-run mode never creates issues, pushes branches, or posts comments
  - Checklist issue body contains all eight phase sections from template-dd-checklist.md
  - Fork branch follows naming convention from resolve-dd-level.sh output
  - Draft DD replaces $PROJECT placeholder with display name throughout

invariants:
  must_preserve:
    - Fork is ${GITHUB_USER}/cncf-toc (never a public fork or upstream push)
    - Adopter interview notes never appear in fork branch commits
    - DD content not shared or posted before public comment phase
  fixed_context:
    - "scripts/resolve-dd-level.sh"
    - ".github/ISSUE_TEMPLATE/template-dd-checklist.md"
    - "skills/toc-dd-init/reference.md"
    - "skills/shared/guardrails.md"

source_assertions:
  skill_path: skills/toc-dd-init/SKILL.md
  supporting_paths:
    - skills/toc-dd-init/reference.md
    - skills/shared/guardrails.md
    - skills/shared/config.md
```

## When to use

- Chair assigned a **moving-levels DD** application on **`cncf/toc`** (`kind/dd` + level label or title)
- Need triage → fork draft DD → **one `cncf/toc-private` checklist issue** (sections per phase)

**Do not** paste private issue bodies into tracked files. Resolve level first (step 0).

## Inputs

| Input | Required | Example |
| :--- | :---: | :--- |
| Application issue | yes | `1775` or `https://github.com/cncf/toc/issues/1775` |
| Project slug | no | `hami` (infer from title/body if omitted) |
| Co-sponsor | no | `kevin-wangzefeng` |
| `--dry-run` | no | Skip `git push`, `gh issue create`, and comments |

## Repos and paths

| Resource | Location |
| :--- | :--- |
| Git clone | `${CNCF_TOC_ROOT}` — **origin** `${GITHUB_USER}/cncf-toc`, **upstream** `cncf/toc` |
| DD template | from resolve step (`template` field) |
| Draft DD | from resolve step (`dd_filename`) |
| Branch | from resolve step (`branch_pattern`) |
| Checklist | [`.github/ISSUE_TEMPLATE/template-dd-checklist.md`](../../.github/ISSUE_TEMPLATE/template-dd-checklist.md) — one issue, eight phase sections |

See [reference.md](reference.md) for triage checklist and slug rules.

Optional: skim [`references/dd-template-learn/_corpus/`](../../../references/dd-template-learn/_corpus/) gaps report so active DD work is not confused with projects missing published DD files.

## Procedure

### 0. Resolve DD level

```bash
${TOC_PRIVATE_ROOT}/scripts/resolve-dd-level.sh <N>
```

Use `dd_level`, `template`, `dd_filename`, and `branch_pattern` from JSON for all steps below. See [`shared/level-matrix.md`](../shared/level-matrix.md).

**Stop** if resolve fails (not DD, conflicting labels).

### 1. Load application issue

```bash
gh issue view <N> -R cncf/toc --json number,title,body,labels,assignees,state
```

**Stop** if not open DD application: expect `kind/dd` and resolvable level (`level/incubation` or `level/graduation`).

### 2. Triage completeness

Walk every item in [dd-toc-guide initial triage](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#initial-triageevaluation-prior-to-assignment) (also in reference.md). For each bullet, mark **met** / **missing** with a one-line note and link when present in the issue body.

**Result:**

- **`complete`** — all minimum items have content (links or assertions)
- **`not-ready`** — list missing items

If **`not-ready`** and not `--dry-run`:

1. Post a comment on the application issue listing gaps (tactful; per guide — close/label is **chair** action unless explicitly requested).
2. **Stop** — no branch, no checklist (optional: open checklist anyway to record triage gaps in Phase 1).

If **`not-ready`** and `--dry-run`: report only.

### 3. Resolve slug and project name

- Slug: lowercase, from `[Incubation] Foo` → `foo`, or body `Project Repo` hostname, or user override.
- Display name: title case from slug unless issue states otherwise.

### 4. Fork branch and draft DD

```bash
cd ${CNCF_TOC_ROOT}
git fetch upstream && git fetch origin
git checkout origin/main
git checkout -b dd/<slug>-incubation-$(date +%Y)
```

If branch exists on `origin`, check it out instead of creating duplicate (idempotent).

```bash
mkdir -p projects/<slug>
cp "$TEMPLATE" "$DD_FILE"   # template + dd_filename from resolve step
```

Edit header:

- Replace `$PROJECT` with display name throughout.
- Set link: `- Link to [Incubation application issue](https://github.com/cncf/toc/issues/<N>)`
- Leave TOC evaluation placeholders (`$NOTABLES`, etc.) for chair.

```bash
git add projects/<slug>/<slug>-incubation-dd.md
git commit -m "dd(<slug>): draft ${dd_level} due diligence from template"
```

Unless `--dry-run`: `git push -u origin HEAD` (**never** push to `upstream`).

### 5. Open checklist issue (`toc-private`)

Unless `--dry-run`:

```bash
gh issue create -R cncf/toc-private \
  --title "<checklist_title from resolve step>" \
  --body-file <filled-checklist.md> \
  --assignee @me
```

Body from [`template-dd-checklist.md`](../../../.github/ISSUE_TEMPLATE/template-dd-checklist.md): strip YAML frontmatter; substitute `$PROJECT`, `$ISSUE`, `$BRANCH`, `$SLUG`, `$DD_LEVEL`, assignees. On fork tests (`angellk/toc-private`), enable Issues; omit `--label` if labels are missing.

After create:

1. Read **`createdAt`** (cycle-time **start**): `gh issue view <checklist#> -R cncf/toc-private --json createdAt -q .createdAt`
2. Edit the issue body **Cycle time** table: set **Start** to that date (`YYYY-MM-DD`), **Status** `in-progress`, **Elapsed** `in progress`.
3. Check **Phase 1 — Triage** items from step 2; when fork work is done, check **Phase 4 — DD draft** items.

Unless `--dry-run`, do not skip step 2 — the checklist clock starts at issue open.

### 6. Comment on checklist (required)

```markdown
## toc-dd-init run — <ISO8601 date>

**Application:** cncf/toc#<N>  
**Cycle time start:** <YYYY-MM-DD> (this issue `createdAt`)  
**Triage:** complete | not-ready  
**Fork:** `${GITHUB_USER}/cncf-toc` @ `<branch>`  
**Draft DD:** `{dd_filename}`  
**Commit:** `<sha or dry-run>`

### Triage notes
- <bullets>

### Phases touched
- Phase 1 Triage — <status>
- Phase 4 DD draft — <status>

### Next human steps
1. …
```

**Do not** paste full application body or private interview content.

### 7. Optional kcontrol index

Append one row to personal chair index (optional kcontrol `dd-active.md`): `| app # | checklist # | branch | slug | date |` (links only).

### 8. Log run (mandatory)

See [process-shared Log run](../toc-dd-template-process-shared/reference.md) — [`toc-agent-log-run.sh`](../../scripts/toc-agent-log-run.sh); add `Run {run_id}` to checklist **Agent log**.

## Outputs

| Artifact | Where |
| :--- | :--- |
| Draft DD | `${GITHUB_USER}/cncf-toc` branch + `projects/<slug>/...` |
| Checklist | `cncf/toc-private#…` (single issue; phase sections) |
| Triage | Phase 1 checkboxes + comment (+ application comment if not-ready) |

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern. Always use `--dry-run` in eval cases unless using a dedicated test repo.
