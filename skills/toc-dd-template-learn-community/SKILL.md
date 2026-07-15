---
name: toc-dd-template-learn-community
description: >-
  Learn from incubation/graduation DD corpus for Contributors and Community;
  evaluate per-criterion documentation; suggest template hints in findings for
  later (no cncf/toc main PR by default).
disable-model-invocation: true
---

# TOC DD template learn — community

**Section:** `## Contributors and Community`

Shared: [../toc-dd-template-learn-shared/reference.md](../toc-dd-template-learn-shared/reference.md) · Section ref: [reference.md](reference.md)

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| `--level` | no | `both` |
| `--dry-run` | no | findings + comment only |
| `--branch` | no | orchestrator branch |
| `--refresh-corpus` | no | force inventory script |

## Procedure (corpus → template)

1. Resolve checklist; note active slug (do not edit active DD in template PRs).
2. Refresh corpus if stale — [dd-corpus-inventory.sh](${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh).
3. **Select exemplars** (3 incubation default):
   - `kserve/kserve-incubation-dd.md` (community README index, LFX calendar, promotion PRs)
   - `wasmcloud/2024-wasmCloud-incubation-dd.md` (site contributing guide, LFX chart, non-public channel disclosure)
   - `openfga/openfga-incubation-dd.md` (community docs hub, DevStats recruitment)
4. **Read** each exemplar’s `## Contributors and Community` only. For every checkbox record in findings:
   - **Documentation** (links, channel lists, meeting schedulers)
   - **Checkbox** state vs TOC member judgment
   - **Recommendations** (calendar, channel index, public promotion PRs)
5. Compare against [`community-corpus-dd-patterns.md`](../../../references/dd-template-learn/community/community-corpus-dd-patterns.md).
6. Write `references/dd-template-learn/community/YYYY-MM-DD-<level>.md` with **`## Per-criterion corpus notes`** and **`## Proposed template hints (for later use)`**.
7. Post checklist comment `toc-dd-template-learn-community` with **Template PR:** `none — see findings § Proposed template hints`.

8. **Log run** — see [learn-shared Log run](../toc-dd-template-learn-shared/reference.md); do not skip.

## Active DD (TOC member, not template)

On **angellk/toc-private** only: follow [reference.md](reference.md) + application #1775 assertions; optional LFX Insights block. Process: `@toc-dd-template-process-dd-draft` (Phase 4).

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
