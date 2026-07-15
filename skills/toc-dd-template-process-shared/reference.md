# toc-dd-template-process — shared reference

Used by `@toc-dd-template-process` (orchestrator) and `@toc-dd-template-process-<phase>` skills.

## Paths

| Item | Path |
| :--- | :--- |
| CNCF TOC clone | `${CNCF_TOC_ROOT}` |
| Checklist template | `.github/ISSUE_TEMPLATE/template-dd-checklist.md` |
| Checklist on fork | `angellk/toc-private` — issue per active DD |
| Findings root | `references/dd-template-process/` |
| Phase map | [phases.md](phases.md) |
| Active DD index | `cncf_toc/dd-active.md` |
| DD inventory | `references/dd-template-learn/_corpus/` (reuse; do not duplicate) |
| **Telemetry (staging)** | `cncf_toc/telemetry/` · [`toc-agent-log-run.sh`](../../../cncf_toc/scripts/toc-agent-log-run.sh) |
| **CNCF policies** | [https://www.cncf.io/policies/](https://www.cncf.io/policies/) · [https://github.com/cncf/foundation/tree/main/policies-guidance](https://github.com/cncf/foundation/tree/main/policies-guidance) |
| **Moving levels chair resources (Drive)** | [https://drive.google.com/drive/folders/1sv1lkqOUhpWcKBHdVtYDMYZxZnsU-k89](https://drive.google.com/drive/folders/1sv1lkqOUhpWcKBHdVtYDMYZxZnsU-k89) · [`toc-moving-levels-chair-resources.md`](../../../cncf_toc/references/toc-moving-levels-chair-resources.md) |

## Corpus inventory (reuse)

```bash
${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh
```

Use `_corpus/YYYY-MM-DD-inventory.md` for **open applications**, GTR/governance review issues, and `projects/<slug>/` artifact links. Process skills do not own corpus generation.

## Cycle time (checklist issue)

- **Start** = GitHub `createdAt` of the `toc-private` checklist issue (not application date).
- When **all bullets in a phase** are checked, set that row in the checklist **Phase milestones** table and add to **Agent log**: `Phase N closed — YYYY-MM-DD (+Nd)` (`Nd` = days since start).
- On **Phase 8** complete: set **Finish**, **Elapsed** (calendar days), **Status** `complete`; update [`dd-active.md`](../../../cncf_toc/dd-active.md).

## Findings file (mandatory)

`references/dd-template-process/<phase>/YYYY-MM-DD.md`

```markdown
# <Phase> — process learn findings

- **Date:** YYYY-MM-DD
- **Checklist:** toc-private#N (optional)
- **Active application:** cncf/toc#N (optional)
- **Exemplars:** merged DDs, chair notes, dd-toc-guide anchors

## Checklist phase (current template)
- **Inventory:** which bullets are missing or redundant vs guide
## Patterns from active / recent DDs
## Proposed checklist changes (generic)
## Proposed guide / ops template pointers (links only)
## Out of scope
```

## Checklist comment skeleton

```markdown
## toc-dd-template-process-<phase> — <ISO8601>

**Checklist:** toc-private#N
**Findings:** `references/dd-template-process/<phase>/YYYY-MM-DD.md`

### Checklist changes (this phase only)
- …
- _or: **No checklist change** — …

### Rationale
…
```

## Active DD workflow (chair)

1. **`@toc-dd-init`** — triage application → open checklist → draft DD on **`angellk/toc-private`** branch (e.g. `hami-incubation-dd` / `projects/<slug>/<slug>-incubation-dd.md`). Public `${GITHUB_USER}/cncf-toc` PR is later, not the chair working copy.
2. **`@toc-dd-template-process-<phase>`** — while executing that phase on the checklist; improve phase bullets for the *next* DD.
3. **`@toc-dd-template-learn-<section>`** — separate pass on DD **document** templates (corpus); do not mix project facts into checklist edits.

**DD section ↔ phase map:** [`dd-section-to-process.md`](../../../references/dd-template-learn/_index/dd-section-to-process.md) (Application Process = triage + dd-draft + learn `application-process`).

Session hub example: [`references/dd-template-learn/_index/2026-06-02-hami-dd-and-template-learn.md`](../../../references/dd-template-learn/_index/2026-06-02-hami-dd-and-template-learn.md).

## PR targets

| Change | Target |
| :--- | :--- |
| Checklist template improvements | PR to `angellk/toc-private` (template) or kcontrol `cncf_toc/templates/` then outbound PR |
| `dd-toc-guide.md` | Draft PR to `cncf/toc` only when chair-ready; cite section |
| DD PR templates | **Never** — use `@toc-dd-template-learn*` |

```bash
cd ${CNCF_TOC_ROOT}
git fetch upstream && git fetch origin
# Process PRs are rare on cncf-toc; checklist lives on toc-private fork
```

## Guardrails

- No adopter names or interview quotes in findings or checklist template edits.
- No paste of `toc-private` issue bodies into tracked kcontrol files (links only).
- Do not push to `upstream` on `${GITHUB_USER}/cncf-toc`.
- Do not edit active `projects/<slug>/` DD files in process PRs.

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
  "application": "cncf/toc#N",
  "checklist": "cncf/toc-private#N",
  "slug": "<slug>",
  "dd_level": "incubation|graduation",
  "phase": "<phase>",
  "findings_path": "kcontrol:references/dd-template-process/<phase>/YYYY-MM-DD.md"
}
EOF
```

Include in checklist **Agent log**: `Run {run_id} — {skill} — {ISO8601}`. Use `--buffer-only` if workflow dispatch fails.

## Related

- [`toc-dd-agent.md`](../../../cncf_toc/context/toc-dd-agent.md)
- [`toc-dd-init`](../../toc-dd-init/SKILL.md)
- [`toc-dd-template-learn-shared`](../toc-dd-template-learn-shared/reference.md)
- [https://www.cncf.io/policies/](https://www.cncf.io/policies/) · [https://github.com/cncf/foundation/tree/main/policies-guidance](https://github.com/cncf/foundation/tree/main/policies-guidance) _(chair map: [cncf-project-policies.md](../../../cncf_toc/references/cncf-project-policies.md))_
