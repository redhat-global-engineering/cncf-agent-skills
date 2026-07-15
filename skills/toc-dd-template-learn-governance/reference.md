# governance — section reference

## Extract

- Governance Review augmentation note and header links
- Per-checkbox documentation style from merged incubation/graduation DDs
- Recommendation phrasing (non-blocking, tracking issues, graduation deferrals)
- Vendor neutrality, maintainer list, lifecycle, subprojects
- Graduation-only: two-organization maintainer survivability
- Container image labels (optional evidence for vendor-neutral)

## Corpus evaluation (mandatory on skill run)

**Pattern guide:** [`governance-corpus-dd-patterns.md`](../../../references/dd-template-learn/governance/governance-corpus-dd-patterns.md)

For each DD template bullet under `### Suggested` and `### Required`:

| Evaluate | Questions |
| :--- | :--- |
| **Documentation** | What links, quotes, or metrics did chairs cite? Project assertion vs TOC voice? |
| **Checkbox** | `[x]` with gaps allowed, or `[ ]` until fixed? |
| **Recommendations** | Blocker vs **recommendation (non-blocking)** vs **before graduation**? Issue URL? |
| **Level** | Same criterion stricter on graduation DDs? |

Record results in findings `## Per-criterion corpus notes` — do not copy project-specific issue numbers into template hints (describe pattern only).

### Default exemplars (refresh from inventory)

| Level | Paths under `cncf/toc/projects/` |
| :--- | :--- |
| Incubation | `kserve/kserve-incubation-dd.md`, `openfga/openfga-incubation-dd.md`, `wasmcloud/2024-wasmCloud-incubation-dd.md` |
| Graduation | `crossplane/crossplane-graduation-dd.md`, `knative/knative-graduation-dd.md` |

Also discover via `_corpus/*-inventory.md` and filenames matching `*incubation*` / `*graduation*` with Governance H2.

## Governance Review ↔ DD checkboxes

**Map:** [`governance-review-dd-map.md`](../../../references/dd-template-learn/governance/governance-review-dd-map.md)

| Situation | Chair action |
| :--- | :--- |
| **Review merged** | Intro: “augmented by Governance Review”; pull Must-Fix / Areas for Improvement into checkbox TOC evals |
| **No review** | Intro: chair completes section; mirror corpus **no review** pattern from OpenFGA/KServe/HAMi |
| **Review later** | Draft now; reconcile when `governance-review/` merges |

## Container images (vendor neutrality)

[`dockerfile-maintainer-patterns-graduated.md`](../../../references/dd-template-learn/governance/dockerfile-maintainer-patterns-graduated.md)

## Chair draft pattern (active DD)

1. Inventory **Governance** column.
2. Apply corpus patterns: evidence links + `<!-- (TOC Evaluation goes here) -->` per checkbox.
3. Classify gaps: **blocker** / **recommendation (non-blocking)** / **before graduation** (match incubation vs graduation target level).
4. If no Governance Review: complete every box; link application + `.project` + public governance docs.

## Findings file sections

```markdown
## Per-criterion corpus notes
## Patterns observed
## Gaps vs current template
## Proposed template hints (for later use)
## Out of scope / not imported
```

## Template output (later use only)

- Put incubation/graduation wording under **`## Proposed template hints (for later use)`** in findings — generic snippets only.
- **Do not** commit, push, or open PRs to **`cncf/toc` `main`** unless the owner explicitly asks in-session.
- Checklist comment: **Template PR:** `none — proposals in findings for later`.

## Edit scope (only when owner later opens a template PR)

`## Governance and Maintainers` → before `## Contributors and Community` in `operations/toc-templates/template-dd-pr-{incubation,graduation}.md`.

## Related process skills

`@toc-dd-template-process-triage` · `@toc-dd-template-process-dd-draft`
