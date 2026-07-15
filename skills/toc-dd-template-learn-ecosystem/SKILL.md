---
name: toc-dd-template-learn-ecosystem
description: >-
  Learn from incubation/graduation DD corpus for Ecosystem and Adoption; map
  adopter verification and integrations; suggest template hints in findings for
  later (no cncf/toc main PR by default).
disable-model-invocation: true
---

# TOC DD template learn — ecosystem

**Section:** `## Ecosystem` (includes `#### Adoption` interview blocks)

Shared: [../toc-dd-template-learn-shared/reference.md](../toc-dd-template-learn-shared/reference.md) · Section ref: [reference.md](reference.md)

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| `--level` | no | `both` |
| `--dry-run` | no | findings + comment only |

## Procedure (corpus → template)

1. Resolve checklist; note active slug (no adopter names in template hints).
2. **Select exemplars:** `kserve/kserve-incubation-dd.md`, `openfga/openfga-incubation-dd.md`, `wasmcloud/2024-wasmCloud-incubation-dd.md`.
3. Read `## Ecosystem` and `#### Adoption` only; record per-checkbox notes in findings.
4. Compare [`ecosystem-corpus-dd-patterns.md`](../../../references/dd-template-learn/ecosystem/ecosystem-corpus-dd-patterns.md).
5. Write `references/dd-template-learn/ecosystem/YYYY-MM-DD-<level>.md`.
6. Checklist comment: **Template PR:** `none — see findings § Proposed template hints`.

7. **Log run** — see [learn-shared Log run](../toc-dd-template-learn-shared/reference.md); do not skip.

## Active DD (TOC member)

Phase 4: public adopters + integrations + interim ≥3 adopter evidence. Phase 5 (`@toc-dd-template-process-adopter-interviews` + `@toc-adopter-interview-report`): interviews private on Drive; adopter-approved summaries in Adoption blocks + TOC verification `[x]`. Never put interview text in template-learn findings.

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
