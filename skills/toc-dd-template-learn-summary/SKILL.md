---
name: toc-dd-template-learn-summary
description: >-
  Learn from merged incubation/graduation DDs for the Evaluation Summary section;
  update template-dd-pr-incubation.md and template-dd-pr-graduation.md on ${GITHUB_USER}/cncf-toc;
  write findings to cncf_toc/references; comment on toc-private checklist.
disable-model-invocation: true
---

# TOC DD template learn — summary (`toc-dd-template-learn-summary`)

**Section:** Incubation / Graduation **Evaluation Summary** (`### Criteria Evaluation`, Adoption, Final Assessment; graduation `### Criteria`).

Shared procedure: [../toc-dd-template-learn-shared/reference.md](../toc-dd-template-learn-shared/reference.md) · Anchors: [../toc-dd-template-learn-shared/sections.md](../toc-dd-template-learn-shared/sections.md)

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| `--level` | no | `both` |
| `--since` | no | `2024` |
| `--limit` | no | `10` PRs (supplement only) |
| `--dry-run` | no | findings + comment; no push/PR |
| `--branch` | no | orchestrator branch |
| `--refresh-corpus` | no | force inventory script |

## Procedure

1. Resolve checklist; extract application #.
2. Refresh corpus if stale — [dd-corpus-inventory.sh](${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh).
3. Select exemplars from `_corpus/*-inventory.md` with strong summary phrasing (`$NOTABLES`, `$BLOCKERS`, `$RECOMMENDATIONS`, adoption summary).
4. Read section in exemplar `projects/<slug>/…` files; optional `gh pr diff`.
5. Write `references/dd-template-learn/summary/YYYY-MM-DD-<level>.md`.
6. Compare/edit **summary H2 only** in incubation + graduation templates per `--level`.
7. Commit on `--branch` unless `--dry-run`.
8. Post checklist comment header `toc-dd-template-learn-summary`.

9. **Log run** — see [learn-shared Log run](../toc-dd-template-learn-shared/reference.md); do not skip.

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
