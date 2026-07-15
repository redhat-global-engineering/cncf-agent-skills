# CNCF TOC agent skills (`skills/`)

This directory is the single home for the TOC's agent skills. It contains:

- The **DD (due diligence) agent skills** that assist CNCF TOC chairs and members with
  projects moving levels (incubation / graduation). Each is a self-contained,
  manually-invoked procedure for one step of the DD workflow or for improving the DD
  templates and checklist.
- General-purpose TOC skills such as **[`marp-presentation`](marp-presentation/)** for
  producing CNCF-branded slide decks.

> Read [`shared/guardrails.md`](shared/guardrails.md) at the start of any DD session.
> First-time setup (fork, clone, env, pre-flight) lives in the member onboarding guide
> [`../docs/AGENTS.md`](../docs/AGENTS.md).

## How skills are activated

Skills are invoked **manually** from Cursor (or a compatible agent) with `@<skill-name>`:

1. Open **your `toc-private` fork** as the Cursor workspace root.
2. [`.cursor/skills/`](../.cursor/skills/) holds **symlinks** to each `skills/<skill>/`
   directory — this is how the agent discovers them for `@` invocation.
3. Each skill folder has a **`SKILL.md`** whose frontmatter (`name`, `description`)
   defines the invocation name and trigger. Most DD skills set
   `disable-model-invocation: true`, meaning they run **only when you `@`-mention them**
   (the model will not auto-trigger them).
4. [`.cursor/rules/toc-dd-guardrails.mdc`](../.cursor/rules/toc-dd-guardrails.mdc) loads
   the guardrails (fork-first, privacy, mandatory log-run) for work under `skills/`.

```
@toc-dd-init                       # in the Cursor chat, then follow the skill
.cursor/skills/toc-dd-init  ──►  skills/toc-dd-init/SKILL.md  (+ reference.md)
```

A folder like `toc-dd-init/` contains `SKILL.md` (the procedure) and often a
`reference.md` (lookup tables / detail). `*-shared/` folders (and `shared/`) are
**support data**, not invocable skills.

## Editor / agent support

The skills are written to the open [Agent Skills](https://agentskills.io) standard
(`SKILL.md`), so the **same skill folders** work across multiple agents. Each agent just
needs a discovery directory of symlinks pointing back to `skills/`:

| Agent | Skill discovery | Guardrails / rules |
| :--- | :--- | :--- |
| Claude Code | [`.claude/skills/`](../.claude/skills/) → symlinks to `skills/*` | [`.claude/rules/toc-dd-guardrails.mdc`](../.claude/rules/toc-dd-guardrails.mdc) |
| Cursor | [`.cursor/skills/`](../.cursor/skills/) → symlinks to `skills/*` | [`.cursor/rules/toc-dd-guardrails.mdc`](../.cursor/rules/toc-dd-guardrails.mdc) |
| OpenCode | [`.opencode/skills/`](../.opencode/skills/) → symlinks to `skills/*` | Same SKILL.md format; reads `.opencode/skills/` and `.claude/skills/` |
| VS Code · Copilot CLI · Copilot cloud | [`.github/skills/`](../.github/skills/) → symlinks to `skills/*` | [`.github/instructions/toc-dd-guardrails.instructions.md`](../.github/instructions/toc-dd-guardrails.instructions.md) |

`.cursor/skills/` and `.github/skills/` are **symlinks** (not copies) to the single source
in `skills/`, so any edit here takes effect in every agent immediately. The two
guardrails files carry identical content in each tool's native format (Cursor `.mdc`
rule vs VS Code/Copilot `.instructions.md` with an `applyTo` glob).

> **Note on auto-invocation:** Cursor skills set `disable-model-invocation: true`, so they
> run **only** when you `@`-mention them. Under the Agent Skills standard (VS Code /
> Copilot CLI) a skill is loaded automatically when its `description` matches the task; you
> can still trigger one explicitly (e.g. `/skills` in VS Code chat, or by naming it).

### Adding support for another agent

Mirror the pattern — create the agent's skill directory and symlink each `skills/*`
entry (depth-2 relative target `../../skills/<name>`):

```bash
mkdir -p .github/skills
for d in skills/*/; do
  name="$(basename "$d")"; [ "$name" = shared ] && continue
  ln -sfn "../../skills/$name" ".github/skills/$name"
done
```


## Prerequisites

| Step | Command |
| :--- | :--- |
| Auth | `gh auth login` (access to `cncf/toc` and `cncf/toc-private`) |
| Env | export `TOC_PRIVATE_ROOT`, `CNCF_TOC_ROOT`, `GITHUB_USER` — see [`shared/config.md`](shared/config.md) |
| Pre-flight | `"$TOC_PRIVATE_ROOT/scripts/toc-dd-preflight.sh"` |

## Skill catalog

### General TOC skills

| Skill | Use it to |
| :--- | :--- |
| [`marp-presentation`](marp-presentation/) | Create CNCF-branded slide deck presentations from markdown (Marp) — TOC meetings, DD reviews, TAG liaison updates, annual reports. |

### Start here (DD)

| Skill | Use it to |
| :--- | :--- |
| [`@toc-dd-init`](toc-dd-init/SKILL.md) | **Bootstrap a new DD**: triage a `cncf/toc` application, create the draft DD on your `cncf-toc` fork branch, open the `toc-private` checklist issue, and comment a summary. |
| [`@toc-adopter-interview-report`](toc-adopter-interview-report/SKILL.md) | Turn raw adopter interview notes + transcript into a structured Interview Report and Summary (approved summaries only — keep raw notes private). |

### Checklist process (improve the DD workflow, phases 1–8)

Orchestrator: [`@toc-dd-template-process`](toc-dd-template-process/SKILL.md) — runs the
phase skills below and writes per-phase findings. Run an individual phase when you only
need one:

| Phase | Skill |
| :---: | :--- |
| 1 · Triage | [`@toc-dd-template-process-triage`](toc-dd-template-process-triage/SKILL.md) |
| 2 · Assignment | [`@toc-dd-template-process-assignment`](toc-dd-template-process-assignment/SKILL.md) |
| 3 · Kick-off | [`@toc-dd-template-process-kickoff`](toc-dd-template-process-kickoff/SKILL.md) |
| 4 · DD draft | [`@toc-dd-template-process-dd-draft`](toc-dd-template-process-dd-draft/SKILL.md) |
| 5 · Adopter interviews | [`@toc-dd-template-process-adopter-interviews`](toc-dd-template-process-adopter-interviews/SKILL.md) |
| 6 · Internal TOC review | [`@toc-dd-template-process-internal-review`](toc-dd-template-process-internal-review/SKILL.md) |
| 7 · Public comment | [`@toc-dd-template-process-public-comment`](toc-dd-template-process-public-comment/SKILL.md) |
| 8 · Vote | [`@toc-dd-template-process-vote`](toc-dd-template-process-vote/SKILL.md) |

Shared data: [`toc-dd-template-process-shared/`](toc-dd-template-process-shared/) (`phases.md`).

### DD document template-learn (improve the DD report sections)

Orchestrator: [`@toc-dd-template-learn`](toc-dd-template-learn/SKILL.md) — learns from the
merged-DD corpus and refreshes the incubation/graduation DD templates. Run a single
section to update just one part:

| Section | Skill |
| :--- | :--- |
| Application Process | [`@toc-dd-template-learn-application-process`](toc-dd-template-learn-application-process/SKILL.md) |
| Community & Contributors | [`@toc-dd-template-learn-community`](toc-dd-template-learn-community/SKILL.md) |
| Ecosystem & Adoption | [`@toc-dd-template-learn-ecosystem`](toc-dd-template-learn-ecosystem/SKILL.md) |
| Engineering | [`@toc-dd-template-learn-engineering`](toc-dd-template-learn-engineering/SKILL.md) |
| Governance & Maintainers | [`@toc-dd-template-learn-governance`](toc-dd-template-learn-governance/SKILL.md) |
| Security | [`@toc-dd-template-learn-security`](toc-dd-template-learn-security/SKILL.md) |
| Evaluation Summary | [`@toc-dd-template-learn-summary`](toc-dd-template-learn-summary/SKILL.md) |

Shared data: [`toc-dd-template-learn-shared/`](toc-dd-template-learn-shared/) (`sections.md`, corpus slug/alias maps).

### Sandbox evaluation

| Skill | Use it to |
| :--- | :--- |
| [`@toc-sandbox-evaluate`](toc-sandbox-evaluate/SKILL.md) | Evaluate sandbox applications against TOC criteria and produce review trackers/digests. |

### TAG Liaison

| Skill | Use it to |
| :--- | :--- |
| [`@tag-liaison`](tag-liaison/SKILL.md) | Surface recurring DD findings as TAG initiative proposals after a DD merges. Also generates TAG health reports from initiative activity. See [toc-private#194](https://github.com/cncf/toc-private/issues/194). |

### Shared references (not invocable)

| File | Purpose |
| :--- | :--- |
| [`shared/guardrails.md`](shared/guardrails.md) | Fork-first, privacy, telemetry, dry-run rules — read at session start. |
| [`shared/config.md`](shared/config.md) | Environment variables, remotes, repo-relative paths. |
| [`shared/level-matrix.md`](shared/level-matrix.md) | Incubation vs graduation detection, templates, filenames, branches. |

## Picking a skill

| You want to… | Run |
| :--- | :--- |
| Create a TOC presentation | `marp-presentation` |
| Start DD for a new application | `@toc-dd-init` |
| Work / improve one checklist phase | `@toc-dd-template-process-<phase>` |
| Improve one DD document section | `@toc-dd-template-learn-<section>` |
| Write up an adopter interview | `@toc-adopter-interview-report` |
| Evaluate a sandbox application | `@toc-sandbox-evaluate` |
| Surface DD findings as TAG initiatives | `@tag-liaison` |
| Generate TAG initiative health report | `@tag-liaison` (mode: health-report) |
| Full checklist overhaul (heavy) | `@toc-dd-template-process` |
| Full DD template overhaul (heavy) | `@toc-dd-template-learn` |

## Conventions every skill follows

- **Fork-first:** push to `origin` (your fork) only; `upstream` is fetch-only. Never
  commit skill/template changes to `cncf/toc-private` main — open a PR.
- **Privacy:** never put private issue bodies, adopter names, or interview notes into
  git-tracked files or telemetry — links and IDs only.
- **Level first:** resolve incubation vs graduation with
  `scripts/resolve-dd-level.sh <application#>` before level-specific steps.
- **Dry-run:** use `--dry-run` on `init` and destructive git/gh steps when rehearsing.
- **Log run:** each skill ends by calling `scripts/toc-agent-log-run.sh` (one record per
  invocation) — do not hand-edit `telemetry/runs.ndjson`.

See [`shared/guardrails.md`](shared/guardrails.md) for the authoritative list.

## Skill structure

Each skill follows the [AgentSkills.io](https://agentskills.io/) standard, e.g.:

```
skill-name/
├── SKILL.md                      # Main skill documentation
├── reference.md                  # Lookup tables / detail (optional)
├── customized/                   # Configuration schema (optional)
├── references/                   # Working examples (optional)
└── themes/                       # Brand assets, if applicable
```

## Contributing

To propose a new skill:

1. Open an issue in [cncf/toc](https://github.com/cncf/toc/issues) with the `skill-proposal` label
2. Describe the workflow you want to standardize
3. Provide examples of the current manual process
4. Wait for TOC approval before submitting a PR

### Skill requirements

- Must support a TOC-specific workflow
- Should include CNCF branding where applicable
- Must follow the AgentSkills.io standard format
- Needs working examples / reference material
- Should be platform-agnostic (work with multiple AI tools)

## Questions?

- **TOC GitHub Issues:** https://github.com/cncf/toc/issues
- **TOC Mailing List:** cncf-toc@lists.cncf.io
