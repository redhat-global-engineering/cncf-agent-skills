---
name: toc-dd-template-learn-security
description: >-
  Learn from incubation/graduation DD corpus for Security; evaluate per-criterion
  documentation; map SSA/joint-assessment inventory; suggest template hints in
  findings for later (no cncf/toc main PR by default).
disable-model-invocation: true
---

# TOC DD template learn — security

**Section:** `## Security`

Shared: [../toc-dd-template-learn-shared/reference.md](../toc-dd-template-learn-shared/reference.md) · Section ref: [reference.md](reference.md)

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| `--level` | no | `both` (`incubation`, `graduation`, or `both`) |
| `--dry-run` | no | findings + comment only |
| `--branch` | no | orchestrator branch |
| `--refresh-corpus` | no | force inventory script |

## SSA / joint assessment mapping

| Inventory | Chair DD |
| :--- | :--- |
| **Security self** on `main` | Link in SSA checkbox + DD header; path from `_corpus/*-inventory.md` |
| **Security joint** on `main` | Second link in SSA bullet; intro note “augmented by joint assessment” |
| SSA only | Complete all five Required boxes from SSA + project SECURITY.md; joint note remains template boilerplate |

Pattern guide: [`security-corpus-dd-patterns.md`](../../../references/dd-template-learn/security/security-corpus-dd-patterns.md)

## Procedure (corpus → template)

1. Resolve checklist; note active slug (do not edit active DD in template PRs).
2. Refresh corpus if stale — [dd-corpus-inventory.sh](${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh).
3. **Select exemplars** (3 incubation default):
   - `openfga/openfga-incubation-dd.md` (self + joint + supply-chain depth)
   - `kserve/kserve-incubation-dd.md` (TOC eval in comment slots; tracking issues)
   - `wasmcloud/2024-wasmCloud-incubation-dd.md` (CNCF GHE 2FA + ACL tooling recommendation)
4. **Read** each exemplar’s `## Security` only. For every Required checkbox record in findings:
   - **Documentation** (links, prose placement)
   - **Checkbox** state vs chair judgment
   - **Recommendations** (2FA doc, SECURITY.md index, joint assessment, supply-chain)
5. Compare against [`security-corpus-dd-patterns.md`](../../../references/dd-template-learn/security/security-corpus-dd-patterns.md).
6. Write `references/dd-template-learn/security/YYYY-MM-DD-<level>.md` with **`## Per-criterion corpus notes`** and **`## Proposed template hints (for later use)`**.
7. Post checklist comment `toc-dd-template-learn-security` with **Template PR:** `none — see findings § Proposed template hints`.

8. **Log run** — see [learn-shared Log run](../toc-dd-template-learn-shared/reference.md); do not skip.

## Active DD (chair, not template)

On **angellk/toc-private** only: follow [reference.md](reference.md) + [`2026-06-02-hami-driven.md`](../../../references/dd-template-learn/security/2026-06-02-hami-driven.md) when slug is HAMi. Process: `@toc-dd-template-process-triage` (artifacts) + `@toc-dd-template-process-dd-draft` (write `## Security`).

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
