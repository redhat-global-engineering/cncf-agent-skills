# triage — phase reference

## Checklist must cover

- Application labels (`level/incubation`, `kind/dd`)
- Adoption: adopters link; 5–7 targets; verification sheet vs site
- **GTR** on `cncf/toc` or open `[Tech Review]:` issue — see inventory **GTR** column
- **Governance review** — `governance-review/` or `[Gov. Review]:` / `[Governance Review]:` issue
- Vendor neutrality, CNCF expectations, moving-levels acknowledgement
- Governance / engineering / security / ecosystem links per application template
- Triage comment + board (`ready` / `not-ready`) per [guide](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#initial-triageevaluation-prior-to-assignment)

## Security (Phase 1)

| Check | Source |
| :--- | :--- |
| `SECURITY.md` + GitHub security policy / advisories discoverable | Application + primary repo |
| SSA merged on `cncf/toc` `main` | Inventory **Security self** column (`security-assessment/` or `security-assesment/`) |
| Joint assessment | Inventory **Security joint** — optional at incubation |
| OpenSSF passing badge | If claimed: open [bestpractices.dev](https://www.bestpractices.dev/) project page — do not trust README alone |

Learnings: [`security/2026-06-02-both.md`](../../../references/dd-template-learn/security/2026-06-02-both.md) · cross-walk [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md) § Security

## Community (Phase 1)

| Check | Source |
| :--- | :--- |
| CONTRIBUTING / issue templates | Application + primary + community repos |
| Public channel documented | Slack, Discord, mailing list, or site community page |
| Meeting scheduler / calendar | README, LFX, or CNCF calendar |
| Subproject channels | Application sub-repo list |
| LFX Insights (optional) | For DD draft recruitment evidence |

Learnings: [`community/2026-06-02-both.md`](../../../references/dd-template-learn/community/2026-06-02-both.md) · cross-walk [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md) § Community

## Ecosystem (Phase 1)

| Check | Source |
| :--- | :--- |
| Public adopters list | `.project/ADOPTERS.md`, site, or application |
| Adoption level on list (optional) | OpenFGA-style prod/dev/trial labels |
| Questionnaire / verification sheet | Application issue comment or linked sheet |
| CNCF case studies | [cncf.io/case-studies](https://www.cncf.io/case-studies/) project filter |
| Integrations documented | GTR, SSA, docs site, README |
| CNCF vs non-CNCF labels | Integrations page or DD table |

Learnings: [`ecosystem/2026-06-02-both.md`](../../../references/dd-template-learn/ecosystem/2026-06-02-both.md) · cross-walk [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md) § Ecosystem

## Engineering (Phase 1)

| Check | Source |
| :--- | :--- |
| GTR on `main` or open review issue | Inventory **GTR** column |
| Roadmap / planning tracker | Application + GTR § Scope |
| Architecture / design doc | Application + primary repo `docs/` |
| Release process doc | Application + `RELEASE*.md` or `docs/release-process.md` |
| Recent releases | GitHub Releases/tags (semver cadence) |

Learnings: [`engineering/2026-06-02-both.md`](../../../references/dd-template-learn/engineering/2026-06-02-both.md) · cross-walk [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md) § Engineering

## Inventory

[`dd-corpus-inventory.sh`](${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh) — **Open application** and review issue columns; **Triage board:** [view 9](https://github.com/orgs/cncf/projects/27/views/9).

## Handoff to DD draft

When GTR is on `main`, Phase 4 fills `## Application Process Principles` with the same URL (and opens Governance Review if inventory **Governance** is empty). See [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md).

## Edit scope

`## Phase 1 — Triage` in [`template-dd-checklist.md`](../../../.github/ISSUE_TEMPLATE/template-dd-checklist.md) only.
