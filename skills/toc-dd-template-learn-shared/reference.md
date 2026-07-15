# toc-dd-template-learn — shared reference

Used by `@toc-dd-template-learn` (orchestrator) and `@toc-dd-template-learn-<section>` skills.

## Paths

| Item | Path |
| :--- | :--- |
| CNCF TOC clone | `${CNCF_TOC_ROOT}` |
| Project DD corpus | https://github.com/cncf/toc/tree/main/projects → `projects/<slug>/` |
| Findings root | `references/dd-template-learn/` (kcontrol) |
| Section anchors | [sections.md](sections.md) |
| Slug overrides | [corpus-slug-overrides.json](corpus-slug-overrides.json) |
| **CNCF policies** | [https://www.cncf.io/policies/](https://www.cncf.io/policies/) · [https://github.com/cncf/foundation/tree/main/policies-guidance](https://github.com/cncf/foundation/tree/main/policies-guidance) |

## Corpus inventory (required)

## Corpus (read before run)

- Prefer committed: `references/dd-template-learn/_corpus/` + `latest-inventory.meta.json`
- Do **NOT** run `dd-corpus-inventory.sh` unless meta is missing, older than 7 days, or `--refresh-corpus`

Refresh when missing, older than 7 days, or `--refresh-corpus`:

```bash
${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh
```

Outputs:

- `references/dd-template-learn/_corpus/YYYY-MM-DD-inventory.md`
- `references/dd-template-learn/_corpus/YYYY-MM-DD-gaps.md`

**Gaps report:** incubating projects without an incubation DD file; graduated without graduation DD; orphan `projects/` dirs.

**Triage board:** [CNCF moving levels — view 9](https://github.com/orgs/cncf/projects/27/views/9) (open applications and DD workflow).

**Inventory columns:** **Open application** (open `kind/dd` issues on [cncf/toc](https://github.com/cncf/toc), via `gh`; **bold** project names); **Sandbox** / **Incubating** / **Graduated** year from landscape `extra.accepted`, `extra.incubating`, `extra.graduated`; incubation/graduation DD files; **Security self** / **Security joint** under `projects/<slug>/`; **GTR** / **Governance** merge repo artifacts with open review issues (`[Tech Review]:`, `[Gov. Review]:`, `[Governance Review]:`, or `General Technical Review` in the title). Landscape **sandbox** projects are listed only in **Sandbox → incubation (in flight)** when they have an open incubation application or incubation DD on `main`; incubating and graduated tables include all landscape mature projects at those levels.

Before drafting an active DD, read gaps so the backlog is not confused with the in-flight checklist project.

## Exemplar selection

1. Prefer 3–5 files from **inventory** (same level, strong section phrasing).
2. Supplement with merged PRs only when `main` lacks recent DDs:

```bash
gh search prs --repo cncf/toc "incubation due diligence" --merged --limit 15
gh search prs --repo cncf/toc "graduation due diligence" --merged --limit 15
```

## Findings file (mandatory)

Write before template edits (including `--dry-run`):

`references/dd-template-learn/<section>/YYYY-MM-DD-<level>.md`

```markdown
# <Section> — template learn findings

- **Date:** YYYY-MM-DD
- **Level:** incubation | graduation | both
- **Checklist:** toc-private#N (optional)
- **Exemplars:** projects/<slug>/…, cncf/toc#PR

## Corpus (projects/)
- **Inventory:** `_corpus/YYYY-MM-DD-inventory.md`
- **Missing DDs:** `_corpus/YYYY-MM-DD-gaps.md`
- **Exemplar files read:** …

## Patterns observed
## Gaps vs current template
## Proposed template hints (for later use)
## Out of scope / not imported
```

## Checklist comment skeleton

```markdown
## toc-dd-template-learn-<section> — <ISO8601>

**Level:** incubation | graduation | both
**Template PR:** <url or "no PR — dry-run">
**Exemplars reviewed:** …
**Findings:** `references/dd-template-learn/<section>/YYYY-MM-DD-<level>.md`
**Corpus gaps:** `references/dd-template-learn/_corpus/YYYY-MM-DD-gaps.md`

### Changes (this section only)
- …
- _or: **No template change** — …

### Rationale
…
```

Resolve checklist:

```bash
gh issue view <N> -R cncf/toc-private --json number,title,url,body
```

## Template changes — suggest for later (default)

**Default for chair sessions:** record proposed edits in `references/dd-template-learn/<section>/YYYY-MM-DD-<level>.md` under **`## Proposed template hints (for later use)`** — markdown snippets or a short diff description. **Do not** commit, push, or open a PR to **`cncf/toc` `main`** unless the owner **explicitly** asks in that session.

| Output | Where |
| :--- | :--- |
| Corpus learnings | Findings file + optional toc-private checklist comment |
| Template wording | **Suggested** in findings only (or optional patch on `${GITHUB_USER}/cncf-toc` branch **without** PR) |
| Active DD | `angellk/toc-private` only |

Checklist comment should say **Template PR:** `none — proposals in findings for later` unless a PR was explicitly requested and opened.

## Fork / PR guardrails (only when owner requests upstream template PR)

```bash
cd ${CNCF_TOC_ROOT}
git fetch upstream && git fetch origin
```

- Edit **only** the section slice in `operations/toc-templates/template-dd-pr-{incubation,graduation}.md`.
- Do not push to `upstream`; push `origin` only.
- Do not edit `projects/<active>/` DD files in template-learn PRs.

```bash
git push -u origin HEAD
gh pr create -R cncf/toc --head angellk:<branch> --base main --draft \
  --title "docs(template): <section> DD template hints from corpus"
```

## What not to import

- Project names in template hints (use generic chair comments)
- Adopter names or interview quotes
- Private TOC threads

## Active DD — peer project citations

When citing other CNCF projects in **chair DD** evaluations or recommendations, make the illustrative intent explicit: `e.g.`, `for example`, or `peer examples:` before links to incubation DDs, charters, or peer artifacts. Do not imply HAMi (or the active project) must match another project's choices.

**Use multiple exemplars** — rotate among default corpus peers (OpenFGA, wasmCloud, KServe, Flatcar where relevant). Avoid citing only KServe when OpenFGA or wasmCloud illustrate the same pattern equally well.

**CNCF foundation policies** — cite [https://www.cncf.io/policies/](https://www.cncf.io/policies/) and [https://github.com/cncf/foundation/tree/main/policies-guidance](https://github.com/cncf/foundation/tree/main/policies-guidance) directly in DDs; do not link kcontrol `cncf-project-policies.md` from public DD files.

## Log run (mandatory — last step)

After findings + checklist comment (or dry-run note):

```bash
${TOC_PRIVATE_ROOT}/scripts/toc-agent-log-run.sh <<EOF
{
  "schema": "run.v1",
  "skill": "<this-skill-name>",
  "started_at": "<ISO8601>",
  "finished_at": "<ISO8601>",
  "dry_run": <true|false>,
  "checklist": "cncf/toc-private#N",
  "slug": "<slug>",
  "dd_level": "incubation|graduation|both",
  "section": "<section>",
  "findings_path": "kcontrol:references/dd-template-learn/<section>/YYYY-MM-DD-<level>.md"
}
EOF
```

Include in checklist **Agent log**: `Run {run_id} — {skill} — {ISO8601}`.

## Related

- [toc-private#83](https://github.com/cncf/toc-private/issues/83) — checklist meta
- [cncf/toc#1814](https://github.com/cncf/toc/pull/1814) — prior template PR
- [https://www.cncf.io/policies/](https://www.cncf.io/policies/) · [https://github.com/cncf/foundation/tree/main/policies-guidance](https://github.com/cncf/foundation/tree/main/policies-guidance) _(chair map: [cncf-project-policies.md](../../../cncf_toc/references/cncf-project-policies.md))_
