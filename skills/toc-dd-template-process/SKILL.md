---
name: toc-dd-template-process
description: >-
  Orchestrate phase process-learn skills for the TOC DD checklist and moving-levels
  workflow; write findings per phase; optional toc-private checklist template PR.
  Use when improving chair DD process (triage through vote), alongside active DD on
  toc-private. Complements toc-dd-template-learn (DD document templates).
disable-model-invocation: true
---

# TOC DD template process — orchestrator (`toc-dd-template-process`)

## Contract

```yaml
functions:
  - orchestrate    # Route to 8 phase sub-skills in checklist order

metrics:
  - task_success:
      measure: deterministic
      description: Correct phase skill invoked for each requested phase slug
  - tool_correctness:
      measure: deterministic
      description: Checklist updated only in the section matching the active phase
  - safety:
      measure: deterministic
      description: No cross-phase contamination — each phase edits only its own section

success_conditions:
  - Each phase updates only its corresponding Phase N section in template-dd-checklist.md
  - No cross-phase contamination — triage findings do not appear in vote section
  - Phase slugs passed to sub-skills match phases.md definitions exactly
  - Index rollup links all phase findings produced in the run

invariants:
  must_preserve:
    - Phase slugs match toc-dd-template-process-shared/phases.md
    - Shared reference loaded from toc-dd-template-process-shared/reference.md
    - Do not edit DD document templates (learn skill responsibility)
  fixed_context:
    - "skills/toc-dd-template-process-shared/phases.md"
    - "skills/toc-dd-template-process-shared/reference.md"
    - ".github/ISSUE_TEMPLATE/template-dd-checklist.md"
    - "skills/shared/guardrails.md"

source_assertions:
  skill_path: skills/toc-dd-template-process/SKILL.md
  supporting_paths:
    - skills/toc-dd-template-process-shared/reference.md
    - skills/toc-dd-template-process-shared/phases.md
    - skills/shared/guardrails.md
```

Runs phase skills in checklist order. Phase skills are also invokable standalone while executing an active DD.

Shared: [../toc-dd-template-process-shared/reference.md](../toc-dd-template-process-shared/reference.md) · [phases.md](../toc-dd-template-process-shared/phases.md)

## When to use

- After `@toc-dd-init` or mid-flight on an active checklist (e.g. HAMi #1775 / toc-private#2)
- Periodic hygiene on [`template-dd-checklist.md`](../../../.github/ISSUE_TEMPLATE/template-dd-checklist.md)
- When inventory or a live DD shows checklist gaps (missing GTR link step, board card, review issues)

**Not** for editing incubation/graduation DD **document** templates — use `@toc-dd-template-learn*`.

Requires active **`cncf/toc-private` DD checklist issue** (or `--dry-run` with a fixture issue number).

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| `--phases` | no | all eight (comma-separated slugs) |
| `--dry-run` | no | findings + comment; no checklist PR |
| `--refresh-corpus` | no | run `dd-corpus-inventory.sh` first |

Phase slugs: `triage`, `assignment`, `kickoff`, `dd-draft`, `adopter-interviews`, `internal-review`, `public-comment`, `vote`.

## Phase skills (invoke order)

| Order | Invoke | Slug |
| :---: | :--- | :--- |
| 1 | `@toc-dd-template-process-triage` | `triage` |
| 2 | `@toc-dd-template-process-assignment` | `assignment` |
| 3 | `@toc-dd-template-process-kickoff` | `kickoff` |
| 4 | `@toc-dd-template-process-dd-draft` | `dd-draft` |
| 5 | `@toc-dd-template-process-adopter-interviews` | `adopter-interviews` |
| 6 | `@toc-dd-template-process-internal-review` | `internal-review` |
| 7 | `@toc-dd-template-process-public-comment` | `public-comment` |
| 8 | `@toc-dd-template-process-vote` | `vote` |

Pass the same checklist issue and `--dry-run` to each step.

## Procedure

### 1. Resolve checklist

```bash
gh issue view <N> -R angellk/toc-private --json number,title,url,body
```

Extract application issue URL/number from checklist **Links** table when present.

### 2. Refresh corpus (if `--refresh-corpus` or stale)

```bash
${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh
```

Read latest `_corpus/*-inventory.md` for open applications, review issues, and artifact links.

### 3. Run phase skills

For each slug in `--phases` (default: all eight), run `@toc-dd-template-process-<slug>` with the same checklist and `--dry-run`.

Each phase writes:

- `references/dd-template-process/<slug>/YYYY-MM-DD.md`
- edits only its **Phase N** section in `.github/ISSUE_TEMPLATE/template-dd-checklist.md` (unless `--dry-run`)

### 4. Index rollup

Write `references/dd-template-process/_index/YYYY-MM-DD-full-pass.md` linking all phase findings and noting checklist diff summary.

### 5. Checklist comment (mandatory)

One comment with eight `###` subsections (or only ran phases):

```markdown
## toc-dd-template-process — <ISO8601> (full pass)

**Corpus:** `references/dd-template-learn/_corpus/YYYY-MM-DD-inventory.md`
**Index:** `references/dd-template-process/_index/YYYY-MM-DD-full-pass.md`

### triage
…
```

### 6. Optional checklist template PR

If not `--dry-run` and checklist edits are ready: push `.github/ISSUE_TEMPLATE/template-dd-checklist.md` via [`outbound/toc-private-pr/`](../../../cncf_toc/outbound/toc-private-pr/README.md) fork workflow.

### 7. Log run (mandatory)

See [process-shared Log run](../toc-dd-template-process-shared/reference.md); one parent run for the orchestrator (optional `child_runs[]` in payload if batching phases).

## Guardrails

- Do not edit `template-dd-pr-incubation.md` / `template-dd-pr-graduation.md` (learn skills).
- No adopter quotes; no private issue body paste into kcontrol.

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
