# dd-draft — phase reference

## Checklist must cover

- Fork branch from incubation/graduation DD template
- Application issue URL in DD header
- Section-by-section TOC evaluation (not only project assertions)
- Sub-project scope and licensing
- Draft PR to `cncf/toc` (may stay draft until adopters done)

## Application Process Principles (DD H2)

Chair fills this section during Phase 4. **Do not** use `@toc-dd-template-learn-application-process` to edit the active project DD in a template PR — use learn skill for **corpus → template hints** only.

| Step | Action |
| :--- | :--- |
| 1 | Read application issue Required/Suggested for assertions to paste or paraphrase under `<!-- (Project assertion goes here) -->`. |
| 2 | Inventory row: paste **GTR** file URL (`projects/<slug>/tech-review/…` or review issue); note tracking issue if open. |
| 3 | Inventory **Governance** column: if empty, leave Governance Review unchecked and note in triage/kickoff. |
| 4 | **Suggested:** TAG presentation date + link (often from application; YouTube or tag repo issue). |
| 5 | **Required:** Vendor-neutral and sandbox — project text from application + **TOC Evaluation** in comment slots. |
| 6 | **Due Diligence Review** — check when DD is complete and public comment done. |
| 7 | Mirror completed GTR link in **Engineering** section when that section references technical review. |

Cross-walk: [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md) · learn [`application-process`](../toc-dd-template-learn-application-process/reference.md) · learn [`governance`](../toc-dd-template-learn-governance/reference.md) + [`governance-review-dd-map.md`](../../../references/dd-template-learn/governance/governance-review-dd-map.md).

## Security (DD H2)

Chair fills `## Security` during Phase 4. Learn skill: `@toc-dd-template-learn-security` (corpus → template hints only).

| Step | Action |
| :--- | :--- |
| 1 | Inventory **Security self** URL → DD header (if not already) and SSA checkbox |
| 2 | Read SSA on `main` for reporting process, PST/roles, secure development, OpenSSF appendix |
| 3 | Project repo: SECURITY.md, security policy, advisories — cite under report-issues and response-role bullets |
| 4 | Access control: PR-only/branch protection, OWNERS, 2FA (org doc or CNCF GHE); TOC recommendation for undocumented 2FA |
| 5 | OpenSSF: link bestpractices.dev project; chair verifies **passing** |
| 6 | Joint assessment: if inventory **Security joint** populated, add link; else note SSA-only acceptable for incubation |

Pattern guide: [`security-corpus-dd-patterns.md`](../../../references/dd-template-learn/security/security-corpus-dd-patterns.md) · HAMi example: [`security/2026-06-02-hami-driven.md`](../../../references/dd-template-learn/security/2026-06-02-hami-driven.md)

## Contributors and Community (DD H2)

TOC member fills `## Contributors and Community` during Phase 4. Learn skill: `@toc-dd-template-learn-community` (corpus → template hints only).

| Step | Action |
| :--- | :--- |
| 1 | Map [#1775](https://github.com/cncf/toc/issues/1775) community assertions to each checkbox |
| 2 | Verify CONTRIBUTING paths (primary repo + `Project-HAMi/community`) and issue templates |
| 3 | Channel list: public (Slack, Discord, list, site) + non-public with purpose |
| 4 | Meetings: README Community section, LFX links, Google Doc agenda |
| 5 | Optional **LFX Insights** paragraph (match header date range) |
| 6 | Recruitment: LFX metrics + TOC eval; cite promotion PRs when available |

Pattern guide: [`community-corpus-dd-patterns.md`](../../../references/dd-template-learn/community/community-corpus-dd-patterns.md) · HAMi: [`community/2026-06-02-hami-driven.md`](../../../references/dd-template-learn/community/2026-06-02-hami-driven.md)

## Ecosystem (DD H2)

Phase 4 draft + Phase 5 completion. Learn: `@toc-dd-template-learn-ecosystem`. Interviews: `@toc-dd-template-process-adopter-interviews`.

| Step | Action |
| :--- | :--- |
| 1 | Public adopters: [.project ADOPTERS.md](https://github.com/Project-HAMi/.project/blob/main/ADOPTERS.md) or equivalent |
| 2 | Integrations from GTR/docs; label CNCF ([Volcano](https://volcano.sh/), [Koordinator](https://koordinator.sh/)) |
| 3 | ≥3 adopters: CNCF case studies + verification [sheet](https://docs.google.com/spreadsheets/d/1pzsbeCAeGAytEnViybE4zShy2GSbzdtB6jTh_3KlXiQ/edit#gid=1831100387) |
| 4 | `[ ]` TOC verification until Phase 5 |
| 5 | Fill `#### Adoption` after approved interviews |

Pattern guide: [`ecosystem-corpus-dd-patterns.md`](../../../references/dd-template-learn/ecosystem/ecosystem-corpus-dd-patterns.md) · HAMi: [`ecosystem/2026-06-02-hami-driven.md`](../../../references/dd-template-learn/ecosystem/2026-06-02-hami-driven.md)

## Engineering Principles (DD H2)

Phase 4 only. Learn: `@toc-dd-template-learn-engineering` (corpus → template hints only).

| Step | Action |
| :--- | :--- |
| 1 | **GTR header:** same canonical URL as Application Process / triage inventory (date + `projects/<slug>/tech-review/…`) |
| 2 | **Goals/differentiation:** GTR § Scope + landscape link; TOC concurrence if application left box unchecked |
| 3 | **Use cases:** GTR personas + README/docs site |
| 4 | **Roadmap:** public tracker (#923, ROADMAP.md, RFC repo, project board) |
| 5 | **Architecture:** `design.md` or GTR § Design; component list |
| 6 | **Release process:** in-repo RELEASE*.md; note automation gaps |
| 7 | **Suggested — release history:** verify GitHub Releases/tags with date range |
| 8 | **Suggested — roadmap change:** `[x]` if practiced via issues/meetings; recommend governance doc if silent |

Pattern guide: [`engineering-corpus-dd-patterns.md`](../../../references/dd-template-learn/engineering/engineering-corpus-dd-patterns.md) · HAMi: [`engineering/2026-06-02-hami-driven.md`](../../../references/dd-template-learn/engineering/2026-06-02-hami-driven.md)

## Inventory

[`dd-corpus-inventory.sh`](${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh) — GTR / Governance columns.

## Edit scope

`## Phase 4 — DD draft (fork)` in [`template-dd-checklist.md`](../../../.github/ISSUE_TEMPLATE/template-dd-checklist.md) only.
