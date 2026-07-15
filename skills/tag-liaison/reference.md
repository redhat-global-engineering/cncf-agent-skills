# tag-liaison — Reference

## TAG Charter Mapping

Routes DD findings to the TAG whose charter covers that domain. A finding may route to multiple TAGs if cross-cutting.

| Theme | Primary TAG | Subproject | Source | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Roadmap documentation | — | Project Reviews | DD corpus (20 DDs) | Governance/maturity concern, not TAG-scoped |
| Security policy (multi-repo) | TAG Security and Compliance | — | DD corpus (12 DDs) | Charter: "Proposing project security standards, policies, or tooling" |
| Scale/performance testing | TAG Operational Resilience | — | DD corpus (15 DDs) | Charter: "Performance" and "Testing" sub-domains |
| Container image labeling | TAG Infrastructure | — | DD corpus (8 DDs) | Charter: "Compute" includes container primitives; OCI annotations are infrastructure-level |
| Community growth / contributor recruitment | — | Project Reviews | DD corpus (30 findings / 15 projects) | Open question on ownership post-Contributor Strategy archival |
| Adoption documentation (ADOPTERS.md) | — | Project Reviews | DD corpus (27 findings / 23 projects) | TOC process concern, not TAG-scoped |
| Governance concentration / vendor diversity | — | Project Reviews | DD corpus + governance analysis (71 projects) | Tracked separately in governance review template |
| Security response roles | TAG Security and Compliance | — | DD corpus + CloudNativePG/kgateway DD | Charter: "Proposing project security standards"; K8s SRC as model |
| Release process documentation | TAG Operational Resilience | — | Initiative [#1849](https://github.com/cncf/toc/issues/1849) | Charter: "Management" — lifecycle of cloud native applications |
| Supply chain security (SBOM, signatures) | TAG Security and Compliance | — | Initiative [#1709](https://github.com/cncf/toc/issues/1709) | Existing initiative |
| Specification lifecycle | — | Project Reviews | Initiative [#1744](https://github.com/cncf/toc/issues/1744) | TOC process concern |
| AI/agentic systems guidance | TAG Infrastructure | — | Initiative [#1746](https://github.com/cncf/toc/issues/1746) | Charter: "Compute" includes GPUs/TPUs/accelerators; TAG Workloads covers scheduling/serving but #1746 is about foundations |

## TOC-TAG Liaison Mapping (as of Jul 2026)

Source of truth: `tags/tag-*/README.md` on `cncf/toc`. **Fetch at runtime** — liaisons change with TOC elections and assignments.

```bash
for tag in security-and-compliance developer-experience operational-resilience infrastructure workloads-foundation; do
  echo "=== TAG $tag ==="
  gh api "repos/cncf/toc/contents/tags/tag-$tag/README.md" --jq '.content' | base64 -d | grep -i "liaison"
done
```

### TAGs

| Group | Slug | TOC Liaison(s) | GitHub Handle(s) |
| :--- | :--- | :--- | :--- |
| TAG Security and Compliance | `tag/security-and-compliance` | Karena Angell, Mario Fahlandt | `@angellk`, `@mfahlandt` |
| TAG Developer Experience | `tag/developer-experience` | Mauricio Salatino, Ahmed Bebars, Joseph Sandoval | `@salaboy`, `@abebars`, `@jrsapi` |
| TAG Operational Resilience | `tag/operational-resilience` | Chad Beaudin, Faseela K, Mauricio Salatino, Mario Fahlandt, Jeremy Rickard | `@chadbeaudin`, `@kfaseela`, `@salaboy`, `@mfahlandt`, `@jeremyrickard` |
| TAG Infrastructure | `tag/infrastructure` | Brandt Keller, Faseela K, Alex Chircop | `@brandtkeller`, `@kfaseela`, `@chira001` |
| TAG Workloads Foundation | `tag/workloads-foundation` | Alex Chircop, Jeremy Rickard, Joseph Sandoval, Chad Beaudin | `@chira001`, `@jeremyrickard`, `@jrsapi`, `@chadbeaudin` |

### Subprojects

| Group | Slug | TOC Liaison(s) | GitHub Handle(s) | Chairs |
| :--- | :--- | :--- | :--- | :--- |
| Project Reviews | `sub/project-reviews` | Karena Angell, Brandt Keller, Kevin Wang, Ahmed Bebars | `@angellk`, `@brandtkeller`, `@kevin-wangzefeng`, `@abebars` | TBD (placeholder in README) |
| Mentoring | `sub/mentoring` | (no TOC liaison listed) | — | Prasanth Baskar (`@bupd`), Nate Waddington (`@nate-double-u`) |
| Contributor Strategy and Advocacy | `sub/contributor-strategy-and-advocacy` | (no TOC liaison listed) | — | CNCF staff-led |

### TCGs

| Group | Slug | TOC Liaison(s) | GitHub Handle(s) |
| :--- | :--- | :--- | :--- |
| CNAI TCG | `toc/initiative/AI` | Check `cncf/toc` for current assignment | TBD — fetch at runtime |

### Health report issue assignment rules

When opening `[TAG Health]` issues on `cncf/toc-private`:
1. **TAG-labeled initiatives**: assign to the TOC liaison(s) for that TAG
2. **`sub/project-reviews` initiatives**: assign to Project Reviews liaisons (`@angellk`, `@brandtkeller`, `@kevin-wangzefeng`, `@abebars`)
3. **`sub/mentoring` initiatives**: assign to Mentoring chairs (`@bupd`, `@nate-double-u`)
4. **`sub/contributor-strategy-and-advocacy` initiatives**: assign to TOC Chair for routing (CNCF staff-led, no TOC liaison)
5. **Initiatives with no TAG and no subproject label**: assign to TOC Chair (`@angellk`) and Vice Chair (`@kevin-wangzefeng`) for triage routing
6. If a liaison has left the TOC (check current TOC member list at runtime), skip assignment and note in the issue body

Fetch current liaisons at runtime — do not rely solely on this table:

```bash
for sp in project-reviews-subproject mentoring-subproject contributor-strategy-and-advocacy-subproject; do
  echo "=== $sp ==="
  gh api "repos/cncf/toc/contents/toc_subprojects/$sp/README.md" --jq '.content' | base64 -d | grep -i "liaison\|chair"
done
```

## DD Finding Extraction Patterns

Look for these patterns in the DD PR body to extract actionable findings.

### Section markers

| Pattern | Severity | Description |
| :--- | :--- | :--- |
| `**Non-blocking recommendations:**` | recommended | Items DD suggests but does not require before vote |
| `**Recommendation:**` followed by numbered list | recommended | Conditional approval items |
| `**Required (before vote):**` | must-fix | Blocking items that may indicate checklist gaps |
| `**Required (post-incubation):**` or `**Required (post-graduation):**` | recommended | Follow-up items |
| `**Suggested:**` or `- [ ] **Suggested` | suggested | Criteria the project did not meet |
| `### Areas for Improvement` | suggested | From governance review sections |
| `### Must-Fix Items` | must-fix | From governance review sections |
| `### Points of Excellence` | — | Skip — these are positive, not findings |

### Extraction rules

1. For each section marker found, extract the content until the next section marker or heading
2. Split into individual findings (numbered list items or bullet points)
3. Normalize each finding to a one-line theme + supporting quote
4. Ignore findings that are project-specific and not generalizable (e.g., "fix typo in MAINTAINERS.md")
5. Focus on findings that describe a *class* of issue (e.g., "document security response roles") rather than a *specific instance*

## Recurring Theme Threshold

A theme is considered **recurring** when it appears in **5 or more** merged DDs. Recurring themes trigger the full initiative pipeline:

```
DD merge → initiative opened → TAG does the work → deliverable → DD checklist change
```

This is how OpenSSF badge, CoC cross-linking, and maintainer lifecycle documentation became standard DD checklist items — they started as recurring findings.

## Initiative Issue Body Template

Use this template when drafting initiative issues. The body is constructed manually because `initiative.yml` is a YAML form template — `gh issue create --template` does not support form-based templates with `--body`. The field names below match the `initiative.yml` form field IDs exactly.

The `gh issue create` command uses `--body-file` with the rendered markdown below. The `--title` is set separately to `[Initiative]: $INITIATIVE_TITLE`.

```markdown
### Name

$INITIATIVE_TITLE

### Short description

$ONE_LINE_DESCRIPTION

### Responsible group

$TAG_NAME

_(Must be one or more of: TOC, TAG Developer Experience, TAG Infrastructure, TAG Operational Resilience, TAG Security and Compliance, TAG Workloads Foundation)_

### Does the initiative belong to a subproject?

$YES_OR_NO

### Subproject name

$SUBPROJECT_NAME_OR_BLANK

### Primary contact

$TAG_LEAD_GITHUB_HANDLE_OR_TBD

### Additional contacts

$ADDITIONAL_CONTACTS_OR_BLANK

### Origin

$ORIGIN_TYPE

_(How this initiative was identified. Use one of the values from the origin table below.)_

### Initiative description

**This initiative is a request from the TOC.** During due diligence reviews,
the TOC evaluates projects against incubation and graduation criteria. When the
same finding appears across multiple projects, it signals an ecosystem-wide gap
that would be better addressed through standardized guidance than repeated
per-project recommendations.

This finding has appeared in $RECURRENCE_COUNT DD reports ($EXAMPLE_DD_LIST —
link each as `cncf/toc#NNN`). The most recent DD to surface this was
[$PROJECT_NAME $DD_LEVEL DD](https://github.com/cncf/toc/pull/$DD_PR)
(merged $MERGE_DATE).

**Scope:** $DESCRIPTION_OF_WORK

**Timeline:** $ESTIMATED_TIMELINE_OR_TBD

### Deliverable(s) or exit criteria

- [ ] $DELIVERABLE_1 (e.g., guidance document)
- [ ] $DELIVERABLE_2 (e.g., template)
- [ ] $DELIVERABLE_3 (e.g., DD checklist item update — PR to application template)

### Tracking document for meeting and progress

https://notes.cncf.io/$SLUG

_(Create the HackMD note before opening the issue. If not yet created, use `TBD` and update after.)_
```

### Labels to apply

| Label | When |
| :--- | :--- |
| `kind/initiative` | Always |
| `init/not-started` | Always (initial status) |
| `sub/project-reviews` | Routed to Project Reviews subproject (always for DD-surfaced initiatives) |
| `tag/security-and-compliance` | Routed to TAG Security |
| `tag/developer-experience` | Routed to TAG DevEx |
| `tag/operational-resilience` | Routed to TAG Ops Resilience |
| `tag/infrastructure` | Routed to TAG Infrastructure |
| `tag/workloads-foundation` | Routed to TAG Workloads |

### Initiative status labels (lifecycle)

| Label | Meaning |
| :--- | :--- |
| `init/not-started` | Proposed, awaiting TAG lead review |
| `init/in-progress` | Actively being worked on |
| `init/stale` | No activity in 90+ days |
| `init/complete` | Deliverables submitted and accepted |

### Initiative origin types

Include the **Origin** field in every initiative body so health reports can track where work comes from.

| Origin | Meaning | Example |
| :--- | :--- | :--- |
| `DD finding (automated)` | Surfaced by the tag-liaison agent from a merged DD | Roadmap documentation gap found in HAMi DD |
| `DD finding (manual)` | TOC member identified a recurring DD theme and opened manually | Governance concentration pattern across queue |
| `TOC ask` | TOC member or chair requested the initiative directly | TOC chair requested vendor-neutral coding harness evaluation |
| `TAG self-initiated` | TAG leads proposed based on their charter scope | TAG Security proposed supply chain insights |
| `Community proposal` | Community member filed via initiative template | Cloud Native Sustainability Week |
| `Joint assessment` | Emerged from a TAG + project joint security/technical assessment | Kyverno joint security assessment |
| `Subproject work` | Emerged from an existing TAG subproject's work | Project Reviews identified recurring checklist gap |

When the agent opens an initiative, it always sets origin to `DD finding (automated)` and includes the source DD PR link.

## Existing Initiative Dedup

Before opening a new initiative, check for duplicates:

```bash
gh search issues "[Initiative]" --repo cncf/toc --label "kind/initiative" --state open \
  --json number,title,labels --limit 100
```

**Match criteria:**
- **Title similarity**: if an existing initiative title contains the same key terms (e.g., "roadmap", "security policy", "scale testing"), consider it a match
- **TAG overlap**: if the same TAG is already tagged on a similar initiative
- **Content overlap**: read the existing initiative body to confirm scope overlap

**Actions:**
- **Exact match**: skip the finding, note in summary comment
- **Partial overlap**: open the new initiative but link to the related one in the description
- **No match**: proceed normally

## DD PR Summary Comment Template

Post this comment on the DD PR after processing:

```markdown
## TAG Liaison — Initiative Summary

Processed DD #$DD_PR ($PROJECT_NAME $DD_LEVEL) for actionable findings.

### Findings extracted: $TOTAL_COUNT

| # | Theme | Severity | Routed to | Action |
|---|---|---|---|---|
| 1 | $THEME | $SEVERITY | $TAG | Opened #$ISSUE_NUM |
| 2 | $THEME | $SEVERITY | $TAG | Skipped — covered by #$EXISTING |
| 3 | $THEME | $SEVERITY | — | Not routable (project-specific) |

### Initiatives opened: $OPENED_COUNT
$INITIATIVE_LINKS

### Skipped: $SKIPPED_COUNT
$SKIP_REASONS

---
*Generated by `@tag-liaison` — [toc-private#194](https://github.com/cncf/toc-private/issues/194)*
```

## Health Report — Staleness Thresholds

| Status | Criteria | Action |
| :--- | :--- | :--- |
| Active | Updated within 30 days | None |
| Needs attention | Updated 30–90 days ago | Flag in report |
| Stale | No update in 90+ days | Flag for TAG lead follow-up or closure |
| Orphaned | No assignee and no TAG label | Flag for triage |
