---
name: toc-dd-template-learn-engineering
description: >-
  Learn from incubation/graduation DD corpus for Engineering Principles; map
  GTR, roadmap, architecture, and release process; suggest template hints in
  findings for later (no cncf/toc main PR by default).
disable-model-invocation: true
---

# TOC DD template learn — engineering

**Section:** `## Engineering Principles`

Shared: [../toc-dd-template-learn-shared/reference.md](../toc-dd-template-learn-shared/reference.md) · Section ref: [reference.md](reference.md)

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| `--level` | no | `both` |
| `--dry-run` | no | findings + comment only |

## Procedure (corpus → template)

1. Resolve checklist; note active slug (no project roadmap items in template hints).
2. **Select exemplars:** `kserve/kserve-incubation-dd.md`, `openfga/openfga-incubation-dd.md`, `wasmcloud/2024-wasmCloud-incubation-dd.md`.
3. Read `## Engineering Principles` only; record per-checkbox notes in findings.
4. Compare [`engineering-corpus-dd-patterns.md`](../../../references/dd-template-learn/engineering/engineering-corpus-dd-patterns.md).
5. Write `references/dd-template-learn/engineering/YYYY-MM-DD-<level>.md`.
6. Checklist comment: **Template PR:** `none — see findings § Proposed template hints`.

7. **Log run** — see [learn-shared Log run](../toc-dd-template-learn-shared/reference.md); do not skip.

## Active DD (TOC member)

Phase 4: cite merged GTR URL; verify roadmap, design doc, release-process, and GitHub Releases; TOC concurrence for GTR-satisfied Required boxes; Suggested recommendations for governance/release-doc gaps.

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
