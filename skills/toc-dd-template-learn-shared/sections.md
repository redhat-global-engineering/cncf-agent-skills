# DD template section anchors

Edit scope: lines from the **H2 heading** through the line before the **next H2** in each file.

| Section slug | Incubation H2 | Graduation H2 |
| :--- | :--- | :--- |
| `summary` | `## Incubation Evaluation Summary for $PROJECT` | `## Graduation Evaluation Summary for $PROJECT` |
| `application-process` | `## Application Process Principles` | `## Application Process Principles` |
| `governance` | `## Governance and Maintainers` | `## Governance and Maintainers` |
| `community` | `## Contributors and Community` | `## Contributors and Community` |
| `engineering` | `## Engineering Principles` | `## Engineering Principles` |
| `security` | `## Security` | `## Security` |
| `ecosystem` | `## Ecosystem` | `## Ecosystem` |

## Graduation-only notes

- **Summary:** includes `### Criteria` block after Final Assessment.
- **Governance:** graduation Required merges more maintainer criteria (e.g. two organizations).
- **Ecosystem:** production adopter bar; incubation allows dev/test adopters.

## Template paths (fork)

| Level | File |
| :--- | :--- |
| Incubation | `${CNCF_TOC_ROOT}/operations/toc-templates/template-dd-pr-incubation.md` |
| Graduation | `${CNCF_TOC_ROOT}/operations/toc-templates/template-dd-pr-graduation.md` |

Optional (section skills do not edit by default): `template-dd-public-comment.md`.
