# TOC DD agent guardrails

Encode in skill runs and `.cursor/rules/toc-dd-guardrails.mdc` (toc-private workspace).

## Fork-first

- Push **`origin` only** on `{member}/toc-private` and `{member}/cncf-toc`; **`upstream` is fetch-only**.
- Agent edits to shared skills, scripts, or workflows: **fork branch + PR** — never commit to `cncf/toc-private` main from a skill run.
- Chair active DD: edit **`{member}/toc-private` project branch** (e.g. `hami-incubation-dd`), not another member's branch.

## Privacy

- Do **not** paste private issue bodies, adopter names, interview notes, or Drive paths into git-tracked files or telemetry.
- Telemetry and checklist **Agent log**: links and IDs only (`cncf/toc#N`, `run_id`, phase status).
- Adopter content: Drive by default; `@toc-adopter-interview-report` for approved summaries only.

## Telemetry

- Invoke `scripts/toc-agent-log-run.sh` at skill end — do not hand-edit `telemetry/runs.ndjson`.
- One run record per skill invocation (orchestrators log one parent run).

## Findings

- Generic template learn/process: new dated file under `references/dd-template-learn/` or `references/dd-template-process/` via PR.
- **Create** `YYYY-MM-DD.md` (or `-initials` suffix same day); do not overwrite merged findings files.
- Project-specific DD facts: chair fork branch only.

## Dry-run

- Rehearsals and evals: use `--dry-run` on init and destructive git/gh steps unless using a dedicated test repo.

## Level resolution

- Run `resolve-dd-level.sh` (or read checklist **Links** `dd_level`) before incubation/graduation-specific steps.
- If application labels conflict with checklist title level, **stop** and note in Agent log.

## Corpus

- Prefer committed `references/dd-template-learn/_corpus/` + `latest-inventory.meta.json`.
- Do **not** run `dd-corpus-inventory.sh` locally unless meta is missing or older than 7 days (or user passes `--refresh-corpus`).
