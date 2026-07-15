# ecosystem — section reference

## Extract

- Public adopters list (with adoption level when available)
- ≥3 independent adopters (incubation dev/test vs graduation production)
- TOC verification of adopters (Phase 5)
- CNCF and non-CNCF integrations
- `#### Adoption` interview summary structure

## Corpus evaluation (mandatory on skill run)

**Pattern guide:** [`ecosystem-corpus-dd-patterns.md`](../../../references/dd-template-learn/ecosystem/ecosystem-corpus-dd-patterns.md)

| Evaluate | Questions |
| :--- | :--- |
| **Public list** | ADOPTERS.md, site, `.project`? Levels indicated? |
| **≥3 adopters** | Public case studies + sheet? Independent orgs? |
| **TOC verification** | Interviews complete? Checkbox state honest? |
| **Integrations** | CNCF labeled? Volcano/K8s/etc.? |

### Default exemplars

| Level | Paths |
| :--- | :--- |
| Incubation | `kserve/kserve-incubation-dd.md`, `openfga/openfga-incubation-dd.md`, `wasmcloud/2024-wasmCloud-incubation-dd.md` |

## TOC member draft pattern (active DD)

| Checkbox | Phase | Action |
| :--- | :---: | :--- |
| Public adopters | 4 | Link list; note if levels missing |
| ≥3 adopters | 4–5 | Public evidence in Phase 4; sheet in Phase 5 |
| TOC verification | 5 | `[ ]` until interviews; then “Refer to Adoption” |
| Integrations | 4 | GTR/docs + CNCF callouts |
| `#### Adoption` | 5 | ≥3 summaries; optional `projects/<slug>/` interview file |

Cross-walk: [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md)

## Findings file sections

```markdown
## Per-criterion corpus notes
## Patterns observed
## Gaps vs current template
## Proposed template hints (for later use)
## Out of scope / not imported
```

## Guardrail

Never copy adopter names, quotes, or interview text from sheets/Drive into template hints. Interviews are **private by default**; use `@toc-adopter-interview-report` (toc-private) for write-ups.

## Related process skills

`@toc-dd-template-process-triage` · `@toc-dd-template-process-dd-draft` · `@toc-dd-template-process-adopter-interviews` · `@toc-adopter-interview-report`

## Edit scope (later template PR only)

`## Ecosystem` through end of DD template file.
