# TOC DD agent — member onboarding

**Audience:** TOC members using Cursor (or compatible agent) with a **fork** of [`cncf/toc-private`](https://github.com/cncf/toc-private).

> For the full skill catalog and how `@`-invocation works, see [`../skills/README.md`](../skills/README.md).

## 1. Fork and clone

```bash
gh repo fork cncf/toc-private --clone
cd toc-private
git remote add upstream https://github.com/cncf/toc-private.git 2>/dev/null || true
git fetch upstream
```

## 2. Public TOC clone (for init / DD draft)

```bash
gh repo fork cncf/toc --clone -- ~/Documents/cncf-toc
cd ~/Documents/cncf-toc
git remote rename origin upstream 2>/dev/null || true
git remote add origin "git@github.com:$(gh api user -q .login)/cncf-toc.git"
export CNCF_TOC_ROOT="$PWD"
```

## 3. Environment

Add to your shell profile:

```bash
export TOC_PRIVATE_ROOT="$HOME/Documents/toc-private"   # your fork clone
export CNCF_TOC_ROOT="$HOME/Documents/cncf-toc"
export TOC_TELEMETRY_REPO="cncf/toc-private"            # or your fork when testing
```

See [`skills/shared/config.md`](../skills/shared/config.md).

## 4. Open workspace in Cursor

Open **your toc-private fork** as the workspace root. Skills live under `skills/`; `.cursor/skills/` symlinks point at them for `@` invocation.

## 5. Pre-flight

```bash
"$TOC_PRIVATE_ROOT/scripts/toc-dd-preflight.sh"
# Optional active checklist:
"$TOC_PRIVATE_ROOT/scripts/toc-dd-preflight.sh" --checklist 123
```

Requires `gh auth login` with access to `cncf/toc` and `cncf/toc-private`.

## 6. First dry-run

```bash
"$TOC_PRIVATE_ROOT/scripts/resolve-dd-level.sh" 1775   # example application
```

In Cursor: `@toc-dd-init` with `--dry-run` on a test application (no push, no issue create).

Confirm output references **your fork** (`origin`), not upstream main push.

## Daily work (efficient path)

| Task | Skill |
| :--- | :--- |
| New DD bootstrap | `@toc-dd-init` |
| One checklist phase | `@toc-dd-template-process-<phase>` (e.g. `triage`, `dd-draft`) |
| Template improvement (one section) | `@toc-dd-template-learn-<section>` |
| Adopter write-up | `@toc-adopter-interview-report` |
| Full template overhaul (heavy) | `@toc-dd-template-process` or `@toc-dd-template-learn` |

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before your first PR to agent paths.

## Help

- Level matrix: [`skills/shared/level-matrix.md`](../skills/shared/level-matrix.md)
- Guardrails: [`skills/shared/guardrails.md`](../skills/shared/guardrails.md)
- Meta issue: [toc-private#83](https://github.com/cncf/toc-private/issues/83)
