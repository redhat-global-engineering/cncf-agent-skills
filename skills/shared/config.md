# TOC DD agent — path and repo configuration

Set these in your shell profile or a repo-local `.env` (not committed):

| Variable | Default | Use |
| :--- | :--- | :--- |
| `TOC_PRIVATE_ROOT` | toc-private clone root | Skills, scripts, telemetry, committed `_corpus/` |
| `CNCF_TOC_ROOT` | `~/Documents/cncf-toc` | Public TOC clone (`projects/`, templates) |
| `GITHUB_USER` | `gh api user -q .login` | Your fork owner for `origin` remotes |
| `TOC_TELEMETRY_REPO` | `cncf/toc-private` | Workflow dispatch target for log-run |
| `TOC_CHECKLIST_REPO` | `cncf/toc-private` | Checklist issues (use fork when testing) |
| `CHAIR_HUB_ROOT` | _(optional)_ | kcontrol or personal hub for `dd-active.md` only |

## Remotes (fork-first)

| Clone | `origin` | `upstream` |
| :--- | :--- | :--- |
| toc-private | `{GITHUB_USER}/toc-private` | `cncf/toc-private` |
| cncf-toc | `{GITHUB_USER}/cncf-toc` | `cncf/toc` |

**Fetch upstream; push origin only.** Never push agent or skill changes to `cncf/toc-private` main directly.

## Repo-relative paths (inside toc-private)

| Artifact | Path |
| :--- | :--- |
| Skills | `skills/toc-dd-*` |
| Cursor discovery | `.cursor/skills/` → symlinks to `../skills/*` |
| Scripts | `scripts/` |
| Corpus inventory | `references/dd-template-learn/_corpus/` |
| Telemetry | `telemetry/runs.ndjson`, `telemetry/status/` |
| Checklist template | `.github/ISSUE_TEMPLATE/template-dd-checklist.md` |

## Chair-only (optional)

Personal indexes and session notes may stay in kcontrol (`cncf_toc/dd-active.md`, `command_center/`). Link to toc-private checklist and telemetry — do not duplicate DD content.
