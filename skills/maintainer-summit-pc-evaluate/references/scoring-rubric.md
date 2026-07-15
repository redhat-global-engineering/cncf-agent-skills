# Scoring Rubric — Program Committee Member Evaluation

## Dimensions (100 points total)

| Dimension | Weight | Rationale |
|-----------|--------|-----------|
| Documented Expertise | 25 pts | Verifiable contributions — the foundation |
| Review Quality Potential | 30 pts | The strongest predictor of good CFP reviews |
| Project & Domain Breadth | 20 pts | Can they evaluate across tracks? |
| Community Engagement | 15 pts | Beyond code — organizing, mentoring, advocacy |
| Conference Speaking | 10 pts | Demonstrates content evaluation ability — speakers know what makes a good submission |

### 1. Documented Expertise (25 points)

Verifiable technical contributions — not claims, evidence.

| Points | Criteria |
|:-------|:---------|
| 21-25 | Named maintainer in MAINTAINERS.md of a CNCF project, significant commit history (100+), led releases, SIG/WG chair. All claims in bio verified via GitHub. |
| 15-20 | Org member of CNCF project with meaningful contribution history (50+ commits or PRs), active in SIG/WG. Most bio claims verified. |
| 8-14 | Some CNCF contributions visible but limited. Bio claims partially verifiable. Listed as contributor but not maintainer. |
| 4-7 | Minimal verifiable CNCF contributions. Bio emphasizes titles and affiliations over specific contributions. |
| 0-3 | No verifiable CNCF project contributions. Bio claims cannot be confirmed. No GitHub presence found. |

**Red flags:**
- Bio lists many projects but no commits found in any of them
- Claims "maintainer" status but not listed in any MAINTAINERS.md
- Heavy on marketing/community titles, absent from technical contribution records

**Title collecting penalty:** If an applicant lists 3+ projects/roles but verification shows depth in only 1-2 of them, cap their Expertise score at the level matching what's actually verified — not what's claimed. The breadth of claims without depth is itself a negative signal: it suggests the person optimizes for credentials rather than contribution. A maintainer of 1 project with 500 PRs scores higher than someone claiming involvement in 6 projects with 5 PRs across all of them.

Specific patterns to watch for:
- **Role inflation:** Claims "maintainer" when listed as reviewer or contributor. Claims "TAG Chair" when listed as member. Check the actual governance files.
- **Org collection:** Lists many GitHub org memberships but activity is concentrated in one. Check commit counts per org, not just membership.
- **Certification stacking:** Bios that lead with certifications (CKA, CKAD, CKS, KCNA, KCSA) over contributions. Certifications demonstrate knowledge, not community investment.
- **Program committee stacking:** Lists many LF/CNCF program committees across events. Cross-reference: did they actually serve, or did they apply and get listed? Check the previous PC tab for decline patterns.
- **Conference talk recycling:** Same talk given at 5 different events is 1 talk, not 5. Count unique topics, not total appearances.

**Verifying TAG/SIG/WG leadership claims against governance requirements:**

When someone claims TAG Chair, Tech Lead, or WG Lead, verify against the actual governance expectations — not just whether their name appears in a README.

For **TAG Chairs** (per [tag-governance.md](https://github.com/cncf/toc/blob/main/governance/tag-governance.md)):
- MUST be approved by the TOC — check `tags/tag-*/README.md` on cncf/toc for listing
- Expected 10-20% of working hours — are they showing up? Check:
  - Meeting attendance: do meeting notes list them as present?
  - Issue/PR activity: `gh search issues --author:{handle} --repo cncf/toc` for recent TAG-related activity
  - KubeCon presence: did they organize TAG booth, CFPs, or project pavilion?
  - Initiative oversight: are initiatives under their TAG moving or stale?
  - Reporting: are they providing status updates to the TOC?
- If listed as Chair but no meeting attendance, no issues filed, no initiatives moving — that's a title without the work

For **Tech Leads** (per tag-governance.md):
- MUST be approved by the TOC, nominated by Chairs
- Expected 10-20% of working hours — check:
  - Technical review: are they reviewing white papers, code, or technical docs from the TAG?
  - Subproject oversight: are subprojects they're responsible for active?
  - Issue triage: are they triaging TAG issues and PRs?
  - Meeting attendance: are they attending regular TAG meetings?
- If listed as Tech Lead but no reviews, no triage, no meeting attendance — title without work

For **K8s SIG/WG Leads** (per [kubernetes/community sig-governance.md](https://github.com/kubernetes/community/blob/master/committee-steering/governance/sig-governance.md)):
- Check `kubernetes/community/sigs.yaml` for current listing
- Check meeting notes in the SIG's meeting doc for attendance
- Check OWNERS files in the SIG's repos for approver/reviewer status
- Check `kubernetes/community` issues/PRs for SIG-related activity
- Emeritus leads should be clearly identified — claiming "SIG Lead" when emeritus is role inflation

For **K8s Steering Committee** (per [kubernetes/steering charter](https://github.com/kubernetes/steering/blob/main/charter.md)):
- Elected by the community — check `kubernetes/steering/README.md` for current members and terms
- Responsible for project-wide governance, code of conduct, community health
- Check: are they active in steering issues/PRs? Attending steering meetings? Acting as liaison to SIGs?
- `gh search issues --author:{handle} --repo kubernetes/steering` for recent activity
- Steering is a high-commitment role — listing it should mean visible governance work, not just an election win

For **Project Steering/Governance Committees** (Tekton, Istio, Envoy, etc.):
- Each project defines its own governance structure — check the project's `community/` or `governance/` directory
- Tekton: `tektoncd/community/governance.md` — elected Governance Board with terms
- Istio: `istio/community/steering/` — elected Steering Committee
- Envoy: `envoyproxy/envoy/OWNERS.md` — Senior Maintainers, Maintainers, Senior Extension Maintainers
- Verify: is the person listed for the current term? Are they showing up in governance PRs/issues?

For **K8s Release Team** roles:
- Check `kubernetes/sig-release/releases/release-{version}/release-team.md`
- Roles have different weight:
  - **Release Lead** — highest commitment, drives the entire release cycle. Verify they actually led (release notes credit them, they're in the release retro).
  - **Release Lead Shadow** — meaningful but less commitment. Led a subsequent release? That's the progression signal.
  - **Subteam Lead** (Enhancements, Bug Triage, CI Signal, Release Notes, Comms, Docs) — significant commitment for the release cycle. Check: did they serve for 1 release or multiple?
  - **Subteam Shadow** — entry-level release team. Claims "Release Team member" when they were a shadow for one cycle is inflation.
- Key question: did they progress through release team roles (shadow → lead → release lead), or did they do one cycle and move on? Progression shows sustained commitment.

For **CNCF Ambassador**:
- Ambassadors are listed at `cncf/people` or the CNCF Ambassadors page
- The role requires ongoing community activity — organizing meetups, writing content, mentoring
- Check: is there evidence of ambassador-level activity in the past 12 months? Blog posts, meetup organization, conference presence?
- Ambassador status can become stale — someone appointed in 2022 with no visible activity since is carrying the title without current work

For **any claimed CNCF project — check `.project` file first:**

Before checking MAINTAINERS.md or OWNERS files, check if the project has a `.project/project.yaml` file (per the [cncf/automation dot-project spec](https://github.com/cncf/automation/tree/main/utilities/dot-project)). If present, it contains structured metadata including `project_lead`, `governance.roles_and_teams`, and `governance.contributor_ladder` — machine-readable verification of who holds what role.

```bash
# Check for .project file
gh api "repos/{org}/{repo}/contents/.project/project.yaml" --jq '.content' 2>/dev/null | base64 -d
# Or in root
gh api "repos/{org}/{repo}/contents/project.yaml" --jq '.content' 2>/dev/null | base64 -d
```

As of July 2026, adoption is early — most projects still use MAINTAINERS.md/OWNERS. Check `.project` first; fall back to governance files if not present. As rollout progresses, `.project` becomes the authoritative source.

For **Project Maintainer/Approver/Reviewer** (any CNCF project):
- Each level has different expectations:
  - **Maintainer/Owner**: merge authority, governance votes, release authority. Check OWNERS/MAINTAINERS.md AND recent merge activity (`gh pr list --state merged --author:{handle}` or merger analysis).
  - **Approver**: can approve PRs but may not merge. Check OWNERS files for approver listing AND recent approval activity.
  - **Reviewer**: can review but not approve. Lower bar. Check OWNERS files.
- A maintainer who hasn't merged a PR in 6+ months may be maintainer-in-name-only. Check the project's activity expectations — some projects have explicit emeritus policies.
- Key question: when was their last substantive contribution to the project they claim? Not just a MAINTAINERS.md listing — actual code, reviews, or governance participation.

**The universal verification question: are they doing the work the role requires, or just carrying a title?** Some people were never active in the role — they got listed through a nomination process, an election, or a governance document update and never followed through. Others were active once and stopped. Both score the same: the title without the work is not the role.

**Scoring impact:** If the claimed role is verified as listed but activity doesn't match governance expectations, score at the tier below what the title alone would justify. A TAG Chair who isn't chairing meetings or driving initiatives gets scored as a TAG member, not a Chair. A Release Team Lead from 2 years ago with no subsequent release team involvement is a past contributor, not a current leader. A maintainer listed in MAINTAINERS.md who has never merged a PR is not a maintainer — they hold a file entry.

### 2. Review Quality Potential (30 points)

Will they give concrete, actionable, insightful feedback — or rubber-stamp?

**Primary signal: Previous review data (if available)**

Historical review data from Sessionize team comments provides the strongest signal. Load from the historical review spreadsheets:

- **EU 2026**: `118db7w6PyBRfOEJOBF7Dg4uGY82TWQ8aXBS9f5ZzGdw` (Team comments tab)
- **NA 2025**: `11CPla2PVGAyWcK6QmfZDSG-stCaOpDI4LR6aoHx7FDM` (Team comments tab)

Evaluate on:

| Signal | High quality | Low quality |
|:-------|:------------|:-----------|
| Comment length | Avg >200 chars (analysis, reasoning) | Avg <80 chars (one-liners, labels) |
| Content type | Specific feedback: "this overlaps with session X", "would be better as a workshop because…", "the project has no commits for 6 months" | Generic: "interesting", "product pitch", "COI", single-word labels |
| Coverage | Commented on most/all submissions | Commented on only a few |
| Diversity awareness | Notes speaker diversity, flags all-male panels | No diversity observations |
| Decision reasoning | Explains why accept/decline with specific justification | Rating without explanation |

| Points | Criteria |
|:-------|:---------|
| 25-30 | Previous reviewer with high-quality comments: avg >200 chars, substantive analysis, near-full coverage, specific and actionable feedback. |
| 18-24 | Previous reviewer with solid comments: avg 100-200 chars, reasonable coverage, mostly substantive. OR no previous data but strong PR review history on GitHub showing analytical depth. |
| 10-17 | Previous reviewer with thin comments: avg <100 chars, partial coverage. OR no previous data, moderate GitHub review presence. |
| 5-9 | Previous reviewer with minimal engagement (few comments, low effort). OR no review history at all. |
| 0-4 | Declined previous PC invitations repeatedly. OR no evidence of review capability anywhere. |

**Secondary signal: GitHub PR review quality**

If no previous Sessionize review data exists, assess GitHub PR reviews:
- Sample 5-10 recent PR reviews
- Are comments substantive (multi-line, references to docs/specs, specific suggestions)?
- Or rubber-stamps ("LGTM", empty body, single emoji)?

**Commitment signal: Previous PC decline pattern**

From the `Previous Program Committee` tab:
- Served multiple times → strong commitment signal (+5)
- Served once, returned for more → good signal (+3)
- Served once, declined thereafter → moderate concern (-2)
- Invited but never served (multiple declines) → weak commitment (-5)
- Never invited before → neutral (0)

### 3. Project & Domain Breadth (20 points)

How many CNCF domains can they credibly evaluate?

Map claimed projects to domains:

| Domain | Example Projects |
|:-------|:----------------|
| Container Runtime | containerd, CRI-O, runc |
| Orchestration | Kubernetes, Nomad |
| Networking | Cilium, Envoy, Istio, CNI |
| Observability | Prometheus, OpenTelemetry, Jaeger, Thanos |
| Storage | Rook, Longhorn, CubeFS |
| Security | Falco, OPA, Kyverno, SPIFFE |
| CI/CD | Argo, Tekton, Flux, Backstage |
| App Definition | Helm, Operator Framework, KubeVirt |

| Points | Criteria |
|:-------|:---------|
| 16-20 | Verifiable expertise in 3+ domains. Can credibly evaluate submissions across multiple tracks. |
| 10-15 | Verifiable expertise in 2 domains. Solid coverage of one track, can stretch to a second. |
| 5-9 | Single domain depth. Limited ability to evaluate outside their specialization. |
| 0-4 | Domain unclear or unverifiable. |

### 4. Community Engagement (15 points)

Active in the community beyond code contributions. Score based on **demonstrated impact**, not number of titles held.

| Points | Criteria |
|:-------|:---------|
| 12-15 | Sustained community leadership with visible outcomes: KCD organized (not just listed as organizer), mentees who became contributors, SIG/TAG work that produced deliverables. Quality of involvement over quantity of roles. |
| 8-11 | Active in SIG/TAG as member with evidence of participation (meeting notes, issue comments), community meetup involvement, documentation contributions. |
| 4-7 | Some community involvement but primarily a code contributor. Conference attendee but not organizer. |
| 0-3 | No visible community involvement outside of code commits. |

**Title collecting penalty applies here too.** "CNCF Ambassador, KCD organizer for 5 cities, SIG member in 4 SIGs" sounds impressive but check: did the KCDs actually happen? Are there meeting notes showing SIG participation? A person who organized one successful KCD and mentored 3 contributors scores higher than someone listed as organizer for 5 events they didn't materially contribute to.

### 5. Conference Speaking (10 points)

Speakers understand what makes a submission work — structure, audience fit, technical depth vs marketing. This is directly relevant to CFP evaluation.

Search YouTube for `"{name}" KubeCon OR CNCF` and assess:

| Points | Criteria |
|:-------|:---------|
| 8-10 | 6+ talks at KubeCon/CNCF events. Talks demonstrate analytical depth (architecture, lessons learned, deep dives). |
| 5-7 | 3-5 talks, or fewer talks but all are high technical depth. Includes non-CNCF conferences (FOSSASIA, Conf42) if topic is cloud native. |
| 2-4 | 1-2 talks, or talks are project updates/lightning talks rather than deep technical content. |
| 0-1 | No conference talks found on YouTube. |

**What to assess in the talks themselves:**
- **Technical depth** (architecture, implementation, lessons learned) scores higher than project updates or product demos
- **KubeCon/CNCF talks** score higher than non-CNCF conferences (demonstrates familiarity with the CNCF review process)
- **Maintainer Summit talks specifically** are the strongest signal (they know the audience)
- **Recency matters** — talks from 2024-2026 score higher than pre-2022

**Why this is separate from Community Engagement:** Conference speaking demonstrates *content evaluation* ability. Community engagement demonstrates *relationship and organizing* ability. Both matter for PC work, but they predict different things. A person can be a strong community organizer who has never given a talk, or a prolific speaker with no community organizing experience.

**Title collecting applies here:** Count unique talk topics, not total appearances. The same "Intro to Project X" given at KubeCon NA, KubeCon EU, and 3 KCDs is 1 topic delivered 5 times — score as 1-2 talks, not 6+. Look for whether talks show *progression* in thinking (deeper each time, new findings, updated results) versus repetition.

## Scoring Process

1. Start with the bio — note all claims
2. Cross-reference every claim against `.project` files, GitHub, MAINTAINERS.md, public records
3. If they have previous review history, load it and assess quality
4. Search YouTube for conference talks
5. Score each dimension independently
6. Total the score
7. Flag any unverifiable claims in the assessment

---

Form improvement recommendations are in a separate file: `references/form-recommendations.md` (not loaded during scoring — only needed for form redesign).
