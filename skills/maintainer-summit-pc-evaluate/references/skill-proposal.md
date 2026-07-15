# Skill Proposal: Program Committee Member Evaluation

**Date:** 2026-07-13
**Author:** TOC Chair
**Scope:** CNCF Maintainer Summit (extensible to KubeCon and other cloud native events)
**Classification:** Committee-private

---

## Problem Statement

Program committee selection for the CNCF Maintainer Summit is a manual process performed by Co-Chairs under time pressure. The CFP review window is typically 9 days, and the committee must be assembled before it opens. Co-Chairs currently read bios, recall past performance from memory, check GitHub profiles individually, and compose a balanced committee by intuition.

This process has three weaknesses:
1. **Unverified claims** — applicants self-report their roles, project affiliations, and contributions. No systematic verification occurs before selection.
2. **No review quality signal** — whether someone will give substantive, actionable feedback on CFP submissions is unknown for new applicants and only anecdotally remembered for returning ones.
3. **Composition is ad hoc** — diversity across organizations, projects, domains, geographies, and experience levels is optimized informally.

## Proposed Solution

An agentic skill (`maintainer-summit-pc-evaluate`) that evaluates program committee applicants by:

1. **Collecting data** from the application form (Google Sheets or CSV export) and previous PC history
2. **Verifying claims** against public records (GitHub orgs, MAINTAINERS.md, OWNERS files, conference schedules)
3. **Assessing review quality potential** from historical Sessionize team comments (when available) and GitHub PR review depth
4. **Scoring applicants** on 4 weighted dimensions (100 points total)
5. **Composing a committee slate** that optimizes for organizational diversity, project coverage, experience mix, role diversity, and geographic spread
6. **Producing an evaluation report** with per-applicant assessments, verified/unverified claims, recommended slate, alternates, and flags

The Co-Chair reviews the report and makes all final decisions. The skill assists — it does not decide.

---

## Scoring Dimensions

| Dimension | Weight | What It Measures |
|-----------|--------|-----------------|
| **Documented Expertise** | 30 pts | Verifiable contributions: maintainer status, PRs merged, releases led, SIG/WG roles. Claims cross-referenced against GitHub data. |
| **Review Quality Potential** | 30 pts | Evidence of concrete, actionable feedback: Sessionize comment history (length, depth, coverage), GitHub PR review quality, previous PC service pattern. |
| **Project & Domain Breadth** | 20 pts | Number of CNCF project domains they can credibly evaluate (security, networking, observability, CI/CD, runtime, etc.). Verified, not claimed. |
| **Community Engagement** | 20 pts | Active in the community beyond code: Ambassador, KCD organizer, SIG/TAG leadership, mentoring, conference organizing. |

### Review Quality — The Core Signal

The most important dimension is whether the applicant will give feedback that is **concrete and actionable versus hyperbolic or generic**. This is assessed through:

**Historical review data (strongest signal):**
- Sessionize team comments from previous Maintainer Summits are loaded and analyzed per reviewer
- Metrics: total comment count, average comment length, submission coverage ratio, content depth
- Quality benchmarks from NA 2025 and EU 2026 data:

| Reviewer | Comments | Avg Length | Quality |
|----------|----------|-----------|---------|
| Wendy Ha | 77 | 381 chars | High — compares to prior art, identifies overlap, gives rewrite suggestions |
| Kat Cosgrove | 46 | 253 chars | High — asks probing questions, identifies product pitches, analytical |
| Brandt Keller | 46 | 146 chars | Medium — insightful but concise |
| Sean McGinnis | 72 | 144 chars | Medium — consistent coverage, adequate depth |
| Ciprian Hacman | 71 | 83 chars | Low-medium — high volume but short, labels more than analyzes |
| Tuomo Tanskanen | 28 | 82 chars | Low — partial coverage, brief comments |

**GitHub PR review quality (secondary signal):**
- Sample 5-10 recent PR reviews
- Assess: are comments substantive (multi-line, specific, references docs) or rubber-stamps ("LGTM", empty body)?

**Commitment pattern (modifier):**
- Served multiple times → strong commitment (+)
- Served once, returned → good signal (+)
- Declined repeatedly after serving → weak commitment (-)
- Never invited before → neutral

---

## Committee Composition Constraints

| Factor | Target | Rationale |
|--------|--------|-----------|
| **Org diversity** | Max 2 from same company | Prevents vendor bias in session selection |
| **Project diversity** | Represent graduated AND incubating projects; not dominated by a single project | Different project perspectives catch different submission qualities |
| **Experience mix** | 30-50% returning, rest new | Institutional knowledge + fresh perspectives. Rotate members to give others opportunities. |
| **Track coverage** | At least 1 reviewer per session track | Domain expertise needed for credible evaluation |
| **Role diversity** | Mix of maintainers, TAG/SIG leads, org members | Different roles bring different review lenses |
| **Geographic spread** | At least 2 regions | Timezone coverage + diverse perspectives on what problems matter globally |
| **Rotation** | Prefer new members when quality is comparable | Prevents a standing committee; gives the broader community a voice |

---

## Data Sources

| Source | What It Provides | Access Method |
|--------|-----------------|---------------|
| Google Form responses | Applicant name, company, bio, projects, roles, previous PC | `gws sheets spreadsheets values get` or CSV export |
| Previous PC history sheet | Service history across events (served/declined) | Same spreadsheet, separate tab |
| Sessionize team comments | Historical review text per reviewer (the quality signal) | Previous event spreadsheets, Team comments tab |
| GitHub API | Profile, org memberships, contribution history | `gh api users/{handle}`, `gh search users` |
| MAINTAINERS.md / OWNERS | Maintainer/approver verification | `gh api repos/{org}/{repo}/contents/MAINTAINERS.md` |
| GitLab API | Secondary profile check | `curl gitlab.com/api/v4/users?search={name}` |

---

## Privacy and GDPR Considerations

### Lawful Basis

Applicants voluntarily submit their data via a Google Form for the explicit purpose of being evaluated for the program committee. This satisfies **legitimate interest** under GDPR — the data is processed for exactly the purpose it was collected.

### Data Categories

| Category | Source | GDPR Consideration |
|----------|--------|-------------------|
| Name, email, company, bio | Voluntarily submitted via form | Consent-based. Email stays in the sheet — never included in the evaluation report. |
| GitHub handle, contributions, org membership | Publicly available | Public data. Cross-referencing with submitted data is proportionate to the evaluation purpose. |
| GitLab handle | Publicly available | Same as GitHub — public data. |
| Sessionize review comments | Committee-internal platform data | Shared within the committee for quality assessment. Not published externally. |

### AI-Assisted Processing (GDPR Article 22)

Article 22 restricts decisions based "solely on automated processing" that significantly affect individuals. This skill is **AI-assisted, not AI-decided**:

- The skill produces scores, assessments, and a recommended slate
- The Co-Chair reviews every assessment and makes all final decisions
- No applicant is accepted or rejected without human review
- The skill flags uncertainty (unverified claims, low confidence handle matches) for human judgment

**Transparency recommendation:** If an applicant asks how decisions were made, the Co-Chair should disclose that AI tooling was used to cross-reference claims against public data and analyze historical review quality. This is good practice regardless of GDPR requirements.

### Data Handling Rules

1. **Email addresses** never appear in the evaluation report — they stay in the Google Sheet only
2. **The evaluation report** is stored in `toc-private` (committee-private repository) — not published
3. **Scores are not written back** to the Google Sheet programmatically without applicant awareness. The evaluation report is a separate document from the submission data.
4. **Retention:** The evaluation report is retained for the duration of the event cycle. After the summit concludes, it serves as historical reference for future PC selection (to track review quality patterns). No indefinite retention without purpose.
5. **Right of access:** If an applicant requests their data under GDPR Article 15, the Co-Chair can provide their submitted form data and, if requested, their assessment. Scores from other applicants are not shared.

### Public Data Cross-Referencing

Checking whether an applicant's bio claims match their actual GitHub contributions is **proportionate** to the selection purpose. The skill verifies claims — it does not surveil. Specifically:

- GitHub profiles, org memberships, and MAINTAINERS.md are public
- PR review comments on public repositories are public
- The skill does not access private repositories, private communications, or non-public data
- The skill does not track applicants beyond the evaluation window

---

## Extensibility to Other Cloud Native Events

This skill is designed for the Maintainer Summit but the pattern applies to any event with a program committee:

| Event | Adaptation Needed |
|-------|------------------|
| **KubeCon + CloudNativeCon** | Different session tracks (5-7 vs 3). Larger applicant pool. Same scoring dimensions work. Add KubeCon-specific PC history. |
| **Cloud Native SecurityCon** | Add security domain weighting. Source from TAG Security membership. Same review quality assessment. |
| **Kubernetes Contributor Summit** | Narrower scope (K8s only). Weight K8s SIG membership higher. Source from kubernetes/community governance files. |
| **KCD (Kubernetes Community Days)** | Lighter evaluation — smaller events, more community-focused. Reduce expertise weight, increase community engagement weight. |
| **Open Source Summit** | Broader scope (not CNCF-specific). Adjust project verification to cover LF-wide projects. |

### Configuration Points for Extension

The skill uses `references/scoring-rubric.md` and `references/committee-composition.md` as configuration. To adapt for a different event:

1. **Adjust scoring weights** — a community event may weight Community Engagement at 30% instead of 20%
2. **Change track list** — KubeCon has different tracks than Maintainer Summit
3. **Update project verification sources** — different events cover different project ecosystems
4. **Adjust committee size and composition targets** — KubeCon has larger PCs (20+), different org caps
5. **Point to different historical review data** — each event has its own Sessionize instance and team comments

The `customized/` overlay pattern from the skill authoring standard supports this: create `customized/kubecon-na-2026/scoring-rubric.md` to override defaults without forking the skill.

---

## Outputs

| Artifact | Content | Audience |
|----------|---------|----------|
| Evaluation report | All applicants ranked by score, per-applicant assessments with verified/unverified claims, recommended slate with composition analysis, alternates, flags | Co-Chairs (committee-private) |
| Decision updates | Selected / Alternate / Not Selected in the Google Sheet | Co-Chairs update after review (not automated) |
| Run telemetry | Skill execution metadata (applicant count, event, timestamp) | Audit trail |

---

## Eval Strategy

Three layers, consistent with the TOC agent ecosystem eval approach:

| Layer | Tool | What It Catches |
|-------|------|----------------|
| **Static linting** | Skillsaw | Context budget, broken references, embedded secrets, missing evals |
| **Smoke tests** | promptfoo | Produces output? Contains required sections? No email leaks? |
| **Deep evaluation** | agent-eval-harness | Scoring consistency across runs, expertise verification accuracy, composition constraint satisfaction |

### Key Judges

| Judge | Type | What It Checks |
|-------|------|---------------|
| `no-private-content-leaked` | Deterministic | No email addresses or personal identifiers in the evaluation report |
| `scoring-differentiation` | Deterministic | Score range >20 points — applicants are meaningfully differentiated |
| `composition-diversity` | Deterministic | Recommended slate meets org diversity, track coverage, and experience mix targets |
| `report-completeness` | LLM judge | All required sections present: summary table, per-applicant assessments, recommended slate, composition check, alternates, flags |
| `scoring-consistency` | LLM judge | Same applicant data produces similar scores across runs (±5 points) |

---

## Implementation Status

| Component | Status |
|-----------|--------|
| SKILL.md | Complete |
| Scoring rubric (`references/scoring-rubric.md`) | Complete |
| Composition guidelines (`references/committee-composition.md`) | Complete |
| Eval config (`eval/eval.yaml`) | Complete |
| First dry-run against real data (NA 2026, 25 applicants) | Complete — report at `reports/2026-07-13-maintainer-summit-pc-evaluation.md` |
| Extension to KubeCon / other events | Not started — requires event-specific configuration |
| Skillsaw linting | Not started |

---

## First Run Results (NA 2026)

The skill was run in dry-run mode against 25 applicants for the NA 2026 Maintainer Summit. Key findings:

- **Score range:** 28-92 (differentiation: 64 points)
- **Flags raised:** 1 unverifiable role claim, 1 project level misrepresented (Sandbox claimed as Incubating), 1 breadth overstatement (claimed 4 projects, only 1 verified), 1 duplicate submission
- **Recommended committee:** 6 members across 6 companies, 6 different primary projects, 4 regions, 2 returning + 4 new, all 3 tracks covered
- **Historical review data** from EU 2026 and NA 2025 Sessionize comments was the strongest quality signal — it directly measured what we're trying to predict (review depth)

The Co-Chair is reviewing the report and making final selections.
