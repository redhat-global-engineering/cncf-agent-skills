# security — section reference

## Extract

- Security issue reporting (SECURITY.md, policy, advisories)
- Access control (2FA, branch protection, OWNERS/CODEOWNERS, org ACL tooling)
- Security response roles and disclosure process
- Self-assessment + optional joint assessment links
- OpenSSF Best Practices passing badge (verify at bestpractices.dev)

## Corpus evaluation (mandatory on skill run)

**Pattern guide:** [`security-corpus-dd-patterns.md`](../../../references/dd-template-learn/security/security-corpus-dd-patterns.md)

| Evaluate | Questions |
| :--- | :--- |
| **Documentation** | Which URLs? Inline vs `<!-- (TOC Evaluation) -->`? |
| **Checkbox** | `[x]` with gaps allowed? |
| **Recommendations** | 2FA documentation, SECURITY.md discoverability, supply-chain, joint assessment timing |
| **Level** | Stricter supply-chain / dedicated security team on graduation? |

### Default exemplars

| Level | Paths under `cncf/toc/projects/` |
| :--- | :--- |
| Incubation | `openfga/openfga-incubation-dd.md`, `kserve/kserve-incubation-dd.md`, `wasmcloud/2024-wasmCloud-incubation-dd.md` |
| Graduation | Discover via inventory + `*graduation*dd*` with Security H2 |

## Inventory (triage + draft)

- **Security self** — canonical SSA path on `main` (folder may be `security-assessment` or legacy `security-assesment`)
- **Security joint** — when present, link in SSA bullet

## Chair draft pattern (active DD)

| Checkbox | Chair action |
| :--- | :--- |
| Report issues | SECURITY.md + GitHub security policy/advisories; discoverable from repo root |
| Access control | PR-only / branch rules from SSA or docs; 2FA expectation or CNCF GHE note; OWNERS |
| Response roles | SECURITY.md + SSA resolution section; maintainer/PST ownership |
| SSA | Link inventory **Security self** URL; note joint assessment if/when merged |
| OpenSSF | bestpractices.dev project URL; chair confirms **passing** |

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

`## Security` → before `## Ecosystem` in `operations/toc-templates/template-dd-pr-{incubation,graduation}.md`.

## Related process skills

`@toc-dd-template-process-triage` · `@toc-dd-template-process-dd-draft`
