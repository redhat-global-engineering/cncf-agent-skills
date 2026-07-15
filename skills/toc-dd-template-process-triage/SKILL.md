---
name: toc-dd-template-process-triage
description: >-
  Improve Phase 1 (Triage) of the TOC DD checklist from dd-toc-guide, open applications,
  and inventory; write process findings; comment on toc-private. Use at application
  triage or with toc-dd-init.
disable-model-invocation: true
---

# TOC DD template process — triage (`toc-dd-template-process-triage`)

**Phase:** `## Phase 1 — Triage` — see [phases.md](../toc-dd-template-process-shared/phases.md).

Shared: [../toc-dd-template-process-shared/reference.md](../toc-dd-template-process-shared/reference.md) · Phase notes: [reference.md](reference.md)

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| Application issue | no | from checklist Links |
| `--dry-run` | no | findings + comment; no checklist file commit |
| `--refresh-corpus` | no | force inventory script |

## Procedure

1. Resolve checklist; load application issue if linked (`gh issue view` on `cncf/toc`).
2. Refresh corpus if needed — inventory shows open apps, GTR/gov review issues, `projects/` artifacts.
3. Walk [dd-toc-guide initial triage](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#initial-triageevaluation-prior-to-assignment) vs Phase 1 bullets; note gaps for **this** application (chair checklist) vs **template** improvements.
4. Write `references/dd-template-process/triage/YYYY-MM-DD.md`.
5. Edit **Phase 1 only** in `.github/ISSUE_TEMPLATE/template-dd-checklist.md` (generic bullets; link to review issue patterns).
6. Post checklist comment `toc-dd-template-process-triage`.

7. **Log run** — see [process-shared Log run](../toc-dd-template-process-shared/reference.md); do not skip.

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
