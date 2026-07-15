---
name: toc-dd-template-learn
description: >-
  Orchestrate section template-learn skills for incubation and graduation DD
  templates; refresh cncf/toc projects corpus; one fork PR; combined checklist
  comment on toc-private.
disable-model-invocation: true
---

# TOC DD template learn — orchestrator (`toc-dd-template-learn`)

## Contract

```yaml
functions:
  - orchestrate    # Route to 7 section sub-skills for DD template learning

metrics:
  - task_success:
      measure: deterministic
      description: Correct section skill invoked for each requested section slug
  - tool_correctness:
      measure: deterministic
      description: Each section writes findings to correct output path under references/dd-template-learn/<slug>/
  - evidence_completeness:
      measure: deterministic
      description: Corpus patterns from shared reference consulted for each section

success_conditions:
  - Each section writes findings to references/dd-template-learn/<slug>/YYYY-MM-DD-<level>.md
  - Each section edits only its own H2 slice in the DD templates
  - Corpus inventory refreshed before section skills run
  - Index rollup links all section findings and corpus files

invariants:
  must_preserve:
    - Learn section slugs map to DD template H2 sections
    - Shared reference loaded from toc-dd-template-learn-shared/reference.md
    - Template changes recorded as "for later use" — no PR to cncf/toc main unless owner asks
  fixed_context:
    - "skills/toc-dd-template-learn-shared/reference.md"
    - "scripts/dd-corpus-inventory.sh"
    - "skills/shared/guardrails.md"

source_assertions:
  skill_path: skills/toc-dd-template-learn/SKILL.md
  supporting_paths:
    - skills/toc-dd-template-learn-shared/reference.md
    - skills/shared/guardrails.md
```

Runs section skills in sequence (or a subset). Section skills are also invokable standalone.

Shared: [../toc-dd-template-learn-shared/reference.md](../toc-dd-template-learn-shared/reference.md)

## When to use

- Periodic template hygiene across all sections
- After several merged DDs land on `cncf/toc` `main`
- Before a large incubation or graduation DD draft

Requires active **`cncf/toc-private` DD checklist issue**.

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| `--sections` | no | all seven (comma-separated slugs) |
| `--level` | no | `both` |
| `--since` | no | `2024` |
| `--limit` | no | `10` |
| `--dry-run` | no | no push/PR; still write findings + corpus |
| `--refresh-corpus` | no | force `dd-corpus-inventory.sh` |

## Section skills (invoke order)

| Order | Invoke | Slug |
| :---: | :--- | :--- |
| 1 | `@toc-dd-template-learn-summary` | `summary` |
| 2 | `@toc-dd-template-learn-application-process` | `application-process` |
| 3 | `@toc-dd-template-learn-governance` | `governance` |
| 4 | `@toc-dd-template-learn-community` | `community` |
| 5 | `@toc-dd-template-learn-engineering` | `engineering` |
| 6 | `@toc-dd-template-learn-security` | `security` |
| 7 | `@toc-dd-template-learn-ecosystem` | `ecosystem` |

Pass the same checklist issue, `--level`, `--dry-run`, and shared branch to each step.

## Procedure

### 1. Resolve checklist

```bash
gh issue view <N> -R cncf/toc-private --json number,title,url,body
```

### 2. Refresh corpus (always)

```bash
${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh
```

Read `_corpus/YYYY-MM-DD-gaps.md` for incubating/graduated projects missing DD files.

### 3. Create branch (unless `--dry-run`)

```bash
cd ${CNCF_TOC_ROOT}
git fetch upstream && git fetch origin
git checkout origin/main
git checkout -b dd/template-learn-$(date +%Y-%m)
```

Branch name: pass as `--branch <name>` to each section skill.

### 4. Run section skills

For each slug in `--sections` (default: all seven), run the matching `@toc-dd-template-learn-<slug>` with:

- `--branch dd/template-learn-YYYY-MM`
- same checklist, `--level`, `--dry-run` as orchestrator

Each section writes:

- `references/dd-template-learn/<slug>/YYYY-MM-DD-<level>.md`
- edits only its H2 slice in `template-dd-pr-incubation.md` and/or `template-dd-pr-graduation.md`

### 5. Commit and PR (unless `--dry-run`)

```bash
git add operations/toc-templates/
git commit -m "docs(template): DD template hints from projects corpus (<date>)"
git push -u origin HEAD
gh pr create -R cncf/toc --head angellk:dd/template-learn-YYYY-MM --base main \
  --draft --title "docs(template): incubation and graduation DD template improvements"
```

### 6. Index rollup

Write `references/dd-template-learn/_index/YYYY-MM-DD-full-pass.md` linking:

- all section findings files
- `_corpus/YYYY-MM-DD-inventory.md` and `-gaps.md`
- template PR URL

### 7. Checklist comment (mandatory)

One comment with seven `###` subsections (or only ran sections):

```markdown
## toc-dd-template-learn — <ISO8601> (full pass)

**Template PR:** …
**Corpus:** `references/dd-template-learn/_corpus/YYYY-MM-DD-gaps.md`
**Index:** `references/dd-template-learn/_index/YYYY-MM-DD-full-pass.md`

### summary
…

### governance
…
```

### Log run (mandatory)

See [learn-shared Log run](../toc-dd-template-learn-shared/reference.md); one parent run for the orchestrator.

## Guardrails

- **Template changes:** record in findings as **for later use**; do not open PRs to `cncf/toc` `main` unless the owner explicitly asks (see shared reference).
- Do not push to `upstream`.
- Do not edit active `projects/<slug>/` DD files in template PRs.
- No adopter interview quotes in comments or templates.

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
