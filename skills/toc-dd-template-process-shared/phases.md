# DD process phase map

Edit scope for `@toc-dd-template-process-<phase>`: the matching **Phase N** section in [`.github/ISSUE_TEMPLATE/template-dd-checklist.md`](../../.github/ISSUE_TEMPLATE/template-dd-checklist.md) only — unless the phase skill says otherwise.

| Phase slug | Checklist heading | Primary upstream guide |
| :--- | :--- | :--- |
| `triage` | `## Phase 1 — Triage` | [Initial triage](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#initial-triageevaluation-prior-to-assignment) |
| `assignment` | `## Phase 2 — Assigned` | [Assignment / conflicts](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md) |
| `kickoff` | `## Phase 3 — Kick-off` | Kick-off + staff expectations |
| `dd-draft` | `## Phase 4 — DD draft (fork)` | Draft DD on fork; link application |
| `adopter-interviews` | `## Phase 5 — Adopter interviews` | [Adopter interviews](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#conducting-adopter-interviews) |
| `internal-review` | `## Phase 6 — Internal TOC review` | Internal TOC review before public comment |
| `public-comment` | `## Phase 7 — Public comment` | `template-dd-public-comment.md` |
| `vote` | `## Phase 8 — Vote` | Vote / gitvote tracking |

## Cross-phase artifacts (read, cite in checklist)

| Artifact | Path on `cncf/toc` `main` |
| :--- | :--- |
| DD TOC guide | `operations/dd-toc-guide.md` |
| Kick-off notes template | `operations/toc-templates/template-kickoff-notes.md` |
| Adopter interview request | `operations/toc-templates/template-adopter-interview-request.md` |
| Public comment template | `operations/toc-templates/template-dd-public-comment.md` |
| Moving levels board | https://github.com/orgs/cncf/projects/27/views/9 |
| Project reviews (GTR, gov) | Issues: `[Tech Review]:`, `[Gov. Review]:`, `[Governance Review]:` |

## Distinction from template-learn

| Skill family | Improves |
| :--- | :--- |
| `@toc-dd-template-learn*` | **DD document** templates (`template-dd-pr-incubation.md`, `template-dd-pr-graduation.md`) from `projects/` corpus |
| `@toc-dd-template-process*` | **Chair checklist** and process wiring (`template-dd-checklist.md`, phase workflow) |
