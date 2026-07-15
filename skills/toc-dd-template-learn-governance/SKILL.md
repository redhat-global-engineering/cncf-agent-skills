---
name: toc-dd-template-learn-governance
description: >-
  Learn from incubation/graduation DD corpus for Governance and Maintainers;
  evaluate per-criterion documentation and recommendations; map Governance Review;
  suggest template hints in findings for later (no cncf/toc main PR by default).
disable-model-invocation: true
---

# TOC DD template learn — governance

**Section:** `## Governance and Maintainers`

Shared: [../toc-dd-template-learn-shared/reference.md](../toc-dd-template-learn-shared/reference.md) · Section ref: [reference.md](reference.md)

## Inputs

| Input | Required | Default |
| :--- | :---: | :--- |
| Checklist issue | yes | `toc-private#…` |
| `--level` | no | `both` (`incubation`, `graduation`, or `both`) |
| `--dry-run` | no | default posture: findings + comment only |
| `--branch` | no | orchestrator branch |
| `--refresh-corpus` | no | force inventory script |

## Governance Review mapping

Every DD checkbox maps to the [Governance Review template](https://github.com/cncf/toc/blob/main/toc_subprojects/project-reviews-subproject/governance-review-template.md). Table: [`governance-review-dd-map.md`](../../../references/dd-template-learn/governance/governance-review-dd-map.md).

- **Review present:** DD intro + checkbox text from review **Review** sections + chair sign-off.
- **Review absent:** TOC assignee completes all boxes; do not leave Required empty.

## Procedure (corpus → template)

1. Resolve checklist; note active slug (do not edit active DD in template PRs).
2. Refresh corpus if stale — [dd-corpus-inventory.sh](${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh).
3. **Select exemplars** (3–5) from inventory with governance DD on `main`:
   - **Incubation:** at least two of `kserve`, `openfga`, `wasmcloud` (or other `*incubation*dd*` / `*incubation*.md` with Governance H2).
   - **Graduation:** at least one of `crossplane`, `knative`, `dragonfly`, `otel` (or `*graduation*dd*`).
   - Prefer one file with merged `governance-review/` and one with **no** review (chair-only prose).
4. **Read** each exemplar’s `## Governance and Maintainers` only. For every template checkbox, record in findings:
   - How the criterion is **documented** (links, prose placement, `<!-- (TOC Evaluation) -->` vs inline).
   - **Checkbox state** (`[x]` / `[ ]`) vs chair judgment.
   - **Recommendations** phrasing (tracking issue, non-blocking, before graduation, TOC reviewers suggest).
5. Compare against [`governance-corpus-dd-patterns.md`](../../../references/dd-template-learn/governance/governance-corpus-dd-patterns.md); note incubation vs graduation deltas.
6. Optional: spot-check **container** metadata via [`dockerfile-maintainer-patterns-graduated.md`](../../../references/dd-template-learn/governance/dockerfile-maintainer-patterns-graduated.md) for vendor-neutral criteria only.
7. Write `references/dd-template-learn/governance/YYYY-MM-DD-<level>.md` including **`## Per-criterion corpus notes`** and **`## Proposed template hints (for later use)`** (generic markdown snippets for incubation/graduation templates — **do not** apply on `cncf/toc` or open PR to `main` unless owner explicitly asks).
8. Post checklist comment `toc-dd-template-learn-governance` with **Template PR:** `none — see findings § Proposed template hints`.

9. **Log run** — see [learn-shared Log run](../toc-dd-template-learn-shared/reference.md); do not skip.

## Active DD (chair, not template)

On **angellk/toc-private** only: follow [reference.md](reference.md) + corpus patterns; use Governance Review map when review exists. Template suggestions stay in findings for a future upstream PR.

## Eval

Eval not yet configured — see toc-ecosystem-monitor for the reference pattern.
