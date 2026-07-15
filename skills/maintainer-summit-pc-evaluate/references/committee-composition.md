# Committee Composition Guidelines

## Target Committee Size

8-12 members (default: 10). The Co-Chairs (typically 2-4 people) review all submissions alongside the committee but are pre-selected — they are not part of this evaluation.

## Composition Constraints

Apply these in order. If a constraint blocks a higher-scored candidate, note why and select the next-best.

### 1. Organizational Diversity (hard constraint)

**Rule:** No more than 2 members from the same company.

**Why:** Prevents vendor bias in session selection. A committee dominated by one company's employees will unconsciously favor submissions from their ecosystem.

**How to check:** Use the `Company` field from the application. Normalize company names (e.g., "Isovalent @ Cisco" → count under Cisco; "Red Hat" and "IBM" are separate).

### 2. Experience Mix (target: 40-60% returning)

**Rule:** 40-60% of the committee should have previous Maintainer Summit PC experience.

**Why:** Returning members provide institutional knowledge (what worked before, calibration expectations, Sessionize workflow familiarity). New members bring fresh perspectives and prevent groupthink.

**How to check:** Cross-reference against `Previous Program Committee` tab. Count members who have `Program Committee Member` or `Co-Chair` in any prior event column.

### 3. Track Coverage (hard constraint)

**Rule:** At least one committee member with credible expertise in each session track:
- **Main Track** — project improvements, challenges, standards, collaboration
- **Growing Contributors** — contributor base expansion, mentoring, community building
- **CI/CD/Distribution** — builds, tests, artifact distribution

**Why:** Reviewers need domain knowledge to evaluate submissions in their track. A committee of all Kubernetes maintainers can't credibly evaluate CI/CD pipeline submissions.

**How to check:** Map each member's verified project/domain expertise to tracks.

### 4. Role Diversity (soft constraint)

**Rule:** Include a mix of:
- Graduated/Incubating Project Maintainers (core technical perspective)
- TAG/SIG Chairs or Technical Leads (cross-project perspective)
- Org Members (broader community perspective)
- TOC members who are not Co-Chairs (governance perspective)

**Why:** Different roles evaluate submissions through different lenses. Maintainers assess technical depth. TAG leads assess cross-project relevance. Community members assess accessibility.

### 5. Geographic Spread (soft constraint)

**Rule:** At least 2 geographic regions represented.

**Why:** The review window is typically 7-10 days of async work. Geographic spread ensures timezone coverage and diverse perspectives on what problems matter to maintainers globally.

**How to check:** Infer from company location, known affiliations, or public profiles. Don't ask — infer from available data.

## Alternate Selection

Designate 3-4 alternates ranked by score. Alternates are contacted if selected members decline. Alternates should also satisfy composition constraints if substituted in.

## Conflict of Interest

Flag applicants who:
- Have submitted a talk to the same event's CFP (they'd be reviewing their peers' submissions)
- Work at the same company as a Co-Chair
- Have a known relationship with a Co-Chair that could create perceived bias

COI is not disqualifying — it's disclosed. The Co-Chair decides whether to proceed.
