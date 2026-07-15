# engineering — section reference

## Extract

- GTR completion line + canonical URL (mirror Application Process inventory)
- Landscape differentiation / GTR satisfaction cross-links
- Roadmap mechanism (issue, ROADMAP.md, RFC, project board)
- Architecture overview (design doc or GTR § Design)
- Release process doc + GitHub Releases cadence (Suggested)
- Roadmap change process (Suggested — practice vs governance doc)

## Corpus evaluation (mandatory on skill run)

**Pattern guide:** [`engineering-corpus-dd-patterns.md`](../../../references/dd-template-learn/engineering/engineering-corpus-dd-patterns.md)

| Evaluate | Questions |
| :--- | :--- |
| **GTR** | On `main`? Date + URL in section header? |
| **Differentiation** | GTR scope + landscape link; TOC concurrence one sentence? |
| **Roadmap** | Public tracker active? Change process in gov docs? |
| **Architecture** | design.md or GTR; K8s-native deployment path? |
| **Releases** | RELEASE*.md + semver tags with dates? |
| **Suggested** | Roadmap change + release history honest? |

### Default exemplars

| Level | Paths |
| :--- | :--- |
| Incubation | `kserve/kserve-incubation-dd.md`, `openfga/openfga-incubation-dd.md`, `wasmcloud/2024-wasmCloud-incubation-dd.md` |

## TOC member draft pattern (active DD)

| Checkbox | Phase | Action |
| :--- | :---: | :--- |
| GTR header | 4 | Same URL as triage inventory |
| Goals/differentiation | 4 | GTR § Scope + TOC concurrence if app unchecked |
| Use cases | 4 | GTR personas + docs |
| Roadmap | 4 | Link tracker; note if version-scoped issues |
| Architecture | 4 | design.md + GTR components |
| Release process | 4 | release-process.md; note automation gaps |
| Roadmap change (Suggested) | 4 | `[x]` if practiced; recommend gov doc if gap |
| Release history (Suggested) | 4 | Cite Releases date range |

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

Never copy project-specific roadmap features into template hints.

When drafting **active DD** recommendations, prefix peer-project links with **e.g.** / **for example** / **peer examples:** so citations read as illustrations, not requirements from other projects. Cite **≥2 exemplars** per pattern when possible (OpenFGA, wasmCloud, KServe, Flatcar) — avoid KServe-only references.

## Related process skills

`@toc-dd-template-process-triage` · `@toc-dd-template-process-dd-draft`

## Edit scope (later template PR only)

`## Engineering Principles` → before `## Security` in `operations/toc-templates/template-dd-pr-{incubation,graduation}.md`.
