# DD level matrix (incubation / graduation)

Single source of truth for `@toc-dd-init`, checklist templates, and telemetry. Resolve level from the **application issue** before any bootstrap step.

## Detection order

Run `scripts/resolve-dd-level.sh <application#>` or equivalent logic:

| Signal | Result |
| :--- | :--- |
| Label `level/graduation` + `kind/dd` | `graduation` |
| Label `level/incubation` + `kind/dd` | `incubation` |
| Title `[Graduation] … Graduation Application` | `graduation` |
| Title `[Incubation] …` or `[LEVEL CHANGE] … To Incubation` | `incubation` |
| No `kind/dd` and no level signal | **Stop** — not a DD application |
| Both level labels | **Stop** — fix labels on application |

## Artifact matrix

| `dd_level` | DD template | DD file | Branch pattern | Checklist title |
| :--- | :--- | :--- | :--- | :--- |
| `incubation` | `operations/toc-templates/template-dd-pr-incubation.md` | `projects/<slug>/<slug>-incubation-dd.md` | `dd/<slug>-incubation-YYYY` or `<slug>-incubation-dd` | `[DD Checklist] <Project> — Incubation (#N)` |
| `graduation` | `operations/toc-templates/template-dd-pr-graduation.md` | `projects/<slug>/<slug>-graduation-dd.md` | `dd/<slug>-graduation-YYYY` | `[DD Checklist] <Project> — Graduation (#N)` |

**Level-change to incubation** uses the incubation row. If an incubation DD already exists on `cncf/toc` `main`, init links it in the checklist **Links** table instead of creating a conflicting filename.

**Same slug, both levels:** rare (incubation DD exists, later graduation). Graduation init must **not** overwrite incubation files — use level-specific filenames from this matrix.

## Checklist Links keys (parsed by scripts)

| Key | Example |
| :--- | :--- |
| `application` | `cncf/toc#1775` |
| `dd_level` | `incubation` \| `graduation` |
| `slug` | `hami` |
| `chair-dd-branch` | `hami-incubation-dd` |

## Telemetry

Every `run.v1` record includes `"dd_level": "incubation"` or `"graduation"`. Status JSON files: `telemetry/status/{slug}-{dd_level}.json`.

## Corpus / learn skills

Pass resolved `dd_level` as `--level` when invoking learn skills. Section diffs: `toc-dd-template-learn-shared/sections.md`.
