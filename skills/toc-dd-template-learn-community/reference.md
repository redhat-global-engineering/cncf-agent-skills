# community — section reference

## Extract

- Contributor ladder (Suggested)
- Issue/PR submission process
- Public communications channel(s)
- Full channel list + non-public channel purpose
- Meeting schedulers / CNCF or LFX calendar
- CONTRIBUTING documentation depth
- Contributor activity and recruitment evidence (metrics + PRs)

## Corpus evaluation (mandatory on skill run)

**Pattern guide:** [`community-corpus-dd-patterns.md`](../../../references/dd-template-learn/community/community-corpus-dd-patterns.md)

| Evaluate | Questions |
| :--- | :--- |
| **Documentation** | Central index? Subproject channels? Meeting links current? |
| **Checkbox** | Application vs verified URLs |
| **Recommendations** | Calendar integration, channel README, promotion PRs, WeChat/regional disclosure |
| **Metrics** | LFX Insights / DevStats — cite URL and date range |

### Default exemplars

| Level | Paths under `cncf/toc/projects/` |
| :--- | :--- |
| Incubation | `kserve/kserve-incubation-dd.md`, `wasmcloud/2024-wasmCloud-incubation-dd.md`, `openfga/openfga-incubation-dd.md` |

## TOC member draft pattern (active DD)

| Checkbox | TOC member action |
| :--- | :--- |
| Ladder (Suggested) | [community-membership.md](https://github.com/Project-HAMi/community/blob/main/community-membership.md) or equivalent |
| Issues/changes | CONTRIBUTING.md + issue templates |
| Public channel | At least one: Slack, Discord, list, or site |
| All channels | Bulleted list; non-public + purpose (WeChat, maintainer meetings) |
| Meetings | LFX Zoom / agenda doc / CNCF calendar |
| Contribute | Main + community CONTRIBUTING paths |
| Recruitment | LFX block + recommend public PR examples |

Cross-walk: [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md)

## Findings file sections

```markdown
## Per-criterion corpus notes
## Patterns observed
## Gaps vs current template
## Proposed template hints (for later use)
## Out of scope / not imported
```

## Template output (later use only)

- Generic snippets under **`## Proposed template hints (for later use)`** only.
- **Do not** commit or open PRs to **`cncf/toc` `main`** unless owner explicitly asks.
- Checklist comment: **Template PR:** `none — proposals in findings for later`.

## Edit scope (only when owner later opens a template PR)

`## Contributors and Community` → before `## Engineering Principles` in `operations/toc-templates/template-dd-pr-{incubation,graduation}.md`.

## Related process skills

`@toc-dd-template-process-triage` · `@toc-dd-template-process-dd-draft`
