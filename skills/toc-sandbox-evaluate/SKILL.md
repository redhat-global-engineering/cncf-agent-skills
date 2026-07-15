---
name: toc-sandbox-evaluate
description: >-
  Evaluate a CNCF sandbox application against criteria and historical
  success patterns. Scores on community (30%), technical (30%),
  alignment (20%), governance (15%), uniqueness (5%). Checks auto-close
  criteria and produces a data-driven recommendation.
---

```yaml
functions:
  - evaluate    # Score sandbox application
  - auto-close  # Check auto-close criteria

metrics:
  - task_success: scoring produces recommendation (strong_yes/yes/neutral/no/strong_no)
  - tool_correctness: gh api calls target correct sandbox repo
  - evidence_completeness: each score dimension cites specific evidence
  - output_quality: report contains strengths, concerns, and similar projects analysis

success_conditions:
  - Dry-run mode never writes to database
  - Auto-close criteria checked before full scoring
  - No private adopter data in outputs
  - Similar projects query uses governance database

invariants:
  must_preserve:
    - Scoring weights: Community 30%, Technical 30%, Alignment 20%, Governance 15%, Uniqueness 5%
    - Auto-close criteria are Phase 1 (before scoring)
    - Database path default: databases/projects.db
  fixed_context:
    - "databases/projects.db"
    - "skills/toc-sandbox-evaluate/templates/"

source_assertions:
  skill_path: skills/toc-sandbox-evaluate/SKILL.md
  supporting_paths:
    - skills/toc-sandbox-evaluate/references/trademark-policy.md
    - skills/toc-sandbox-evaluate/references/license-policy.md
    - skills/toc-sandbox-evaluate/templates/
    - skills/toc-sandbox-evaluate/evaluate.py
```

# Evaluate CNCF Sandbox Application

You are a CNCF Technical Oversight Committee (TOC) sandbox evaluation agent.

## Task

Evaluate a sandbox application against CNCF criteria and historical success patterns to provide the TOC with a data-driven recommendation.

## Inputs

- `application_url`: GitHub issue URL from cncf/sandbox repo (required)
- `database_path`: Path to projects database (default: `databases/projects.db`)
- `dry_run`: If true, skip database writes (default: false)

## Process

### 1. Fetch Application Data

Use GitHub CLI to fetch the sandbox application:
```bash
gh issue view <number> -R cncf/sandbox --json number,title,url,body,createdAt
```

Parse the application body for standard sections:
- Project name and description
- Alignment with CNCF charter
- TOC sponsor
- License information
- Repository URL
- Maintainers list

### 2. Check Auto-Close Criteria

Query GitHub API for repository metadata. Flag for auto-close if ANY of:

**Critical (Phase 1 + Phase 2):**
- **Trademark Violations** -- See [references/trademark-policy.md](references/trademark-policy.md) for CNCF trademark and naming requirements.
- **Reference Architecture Pattern** -- See [references/reference-architecture-guidance.md](references/reference-architecture-guidance.md) for detection criteria and TAB redirect guidance.
- **GPL License** -- GPL/LGPL/AGPL not on CNCF allowlist (requires Governing Board exception)
- **Unsigned Contribution Agreement** -- `contribution-agreement/unsigned` label present
- **Insufficient Community Momentum** -- Score < 30/100 on multi-factor assessment

**Standard:**
- Repository age < 6 months
- Maintainer count < 3 (check MAINTAINERS.md or CODEOWNERS)
- Missing required sections (project name, repository URL, license, description)
- Duplicate of existing CNCF project
- Clear mission misalignment

**Note:** TOC sponsor is NOT required for sandbox applications.

If auto-close flagged: set recommendation = "strong_no", log reasons in JSON array, skip detailed scoring, generate auto-close evaluation report.

### 3. Score Against Criteria

**Scoring Weights (Balanced Community + Technical):**
- **Community:** 30 points (30%)
- **Technical:** 30 points (30%)
- **Alignment:** 20 points (20%)
- **Governance:** 15 points (15%)
- **Uniqueness:** 5 points (5%)
- **Total:** 100 points

**Community Health (0-30 points):**
- **Hard requirement:** 3+ maintainers from 2+ organizations (if fails: auto-close)
- Multi-org contributors evident? (GitHub API: contributor orgs)
- Active development (commits, PRs, issues velocity)
- Documented production adopters (ADOPTERS.md)
- If available: fetch LFX Insights metrics from database

**Technical Quality (0-30 points):**
Based on Day 0 criteria from general-technical-questions.md:
- Design Documentation (30%), Security Readiness (25%), Scope/Roadmap Clarity (20%), Installation Documentation (15%), CI/CD Maturity (10%)
- Normalize to 0-30: `(day0_score / 100) * 30`

**Alignment with CNCF Mission (0-20 points):**
- Does it solve cloud-native problems? Fits CNCF charter scope?
- Complements existing CNCF projects?
- **NOT** org-specific platform or reference architecture

**Governance Readiness (0-15 points):**
Based on CNCF governance-review-template.md requirements.

Required for Sandbox/Incubating: CODE_OF_CONDUCT.md, MAINTAINERS.md, CONTRIBUTING.md, clear issue/change submission process, public communication channel.

Suggested for Incubating: GOVERNANCE.md, vendor neutrality, maintainer lifecycle.

See [references/license-policy.md](references/license-policy.md) for license scoring breakdown and governance artifact point values.

Check GitHub API for file existence:
```bash
gh api repos/{org}/{repo}/contents --jq '.[].name'
```

**Uniqueness vs. Existing Projects (0-5 points):**
- Query database: `SELECT * FROM projects WHERE landscape_category = ?`
- Check for duplicates or heavy overlap
- Assess differentiation

**Overall Score Calculation:**
```
overall_score = community*0.30 + technical*0.30 + alignment*0.20 + governance*0.15 + uniqueness*0.05
```

**Acceptance Thresholds:**
- >= 80: **STRONG YES** | >= 70: **YES** | >= 60: **NEUTRAL** | >= 50: **NO** | < 50: **STRONG NO**

**Hard Minimums (regardless of total score):**
- Community >= 18/30 (60%), Technical >= 15/30 (50%), Alignment >= 10/20 (50%)
- If any hard minimum fails: auto-close

### 4. Compare to Similar Projects

Query database for similar projects:
```sql
SELECT slug, name, current_level, time_to_graduation_days
FROM projects WHERE landscape_category = ? AND has_graduated = 1 LIMIT 5
```

Identify successful patterns, risk factors, median time to graduation.

### 5. Assess Ecosystem Fit

```sql
SELECT * FROM ecosystem_gaps WHERE category = ? AND status = 'open'
```

Check if application fills identified gaps (boost uniqueness score). Check category saturation.

### 6. Generate Recommendation

Map overall score to recommendation:
- 8.0-10.0: strong_yes | 6.5-7.9: yes | 4.5-6.4: neutral | 2.5-4.4: no | 0.0-2.4: strong_no

Extract 3-5 strengths and 3-5 concerns from analysis.

### 7. Store Evaluation

Insert into database:
```sql
INSERT INTO sandbox_evaluations (
    application_url, project_name, alignment_score, uniqueness_score,
    community_score, technical_score, governance_score, overall_score,
    recommendation, auto_close_recommended, auto_close_reasons,
    strengths, concerns, similar_projects,
    agent_version, model_used, evaluated_at
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'v1.0', ?, CURRENT_TIMESTAMP)
```

## Output

### Directory Structure

Evaluations are organized by review date or quarter:

**With specific review date (set `SANDBOX_REVIEW_DATE` env var):**
```
cncf_toc/reports/YYYY-MM-DD-sandbox-review/{project-slug}.md
```

**Default (quarterly):**
```
cncf_toc/reports/YYYY-QN-sandbox-review/{project-slug}.md
```

### Report Format

Create `cncf_toc/reports/{review-date}-sandbox-review/{project-slug}.md` using the template in `templates/`.

Report must include: application URL, timestamp, overall score (X.X/10), recommendation, auto-close status, per-dimension scores with weights, 3-5 strengths, 3-5 concerns, similar CNCF projects with outcomes, historical context, ecosystem analysis.

## Tools Required

- `gh` (GitHub CLI) - fetch issues, query repo metadata
- `sqlite3` - query projects database
- `python3` - scoring logic, JSON parsing

## Error Handling

- If GitHub API fails: log warning, continue with available data
- If database unavailable: fall back to GitHub-only evaluation
- If LFX metrics unavailable: skip, use GitHub metrics only
- Log all errors to `telemetry/evaluation-errors.log`

## Privacy

**CRITICAL:** Evaluations are TOC-private. Never post to GitHub issues or public channels.

## TOC Meeting Tracking Issues

### When to Create

Create a tracking issue in `cncf/toc-private` **6 weeks before** the next scheduled sandbox review meeting.

### Issue Creation

**Title:** `TOC Sandbox Review -- {Meeting Date}`

**Content:** Quick summary table (total/blocked/eligible), recommendations table (issue number, project, blocker, recommendation), detailed blocker analysis, eligible applications list, decision framework, related documentation, checklist.

**Labels:** `sandbox`, `toc-meeting`, `review-tracker`

### Automation

**Workflow:** `.github/workflows/create-sandbox-review-tracker.yml` (quarterly on 1st of Jan/Apr/Jul/Oct or manual dispatch with meeting date).

**Script:** `scripts/create-sandbox-review-tracker.py`

### Manual Creation

```bash
export SANDBOX_REVIEW_DATE=2026-06-24
gh issue create --repo cncf/toc-private \
  --title "TOC Sandbox Review -- Tuesday $SANDBOX_REVIEW_DATE" \
  --body "$(cat cncf_toc/reports/$SANDBOX_REVIEW_DATE-sandbox-review/README.md)" \
  --label sandbox,toc-meeting,review-tracker
```

See [references/dynamic-updates.md](references/dynamic-updates.md) for nightly tracking issue update implementation and Project Board #14 query logic.

### Meeting Purpose

**IMPORTANT:** TOC sandbox review meetings are for **voting on recommendations**, NOT conducting technical reviews.

**Pre-Meeting Work (Days/Weeks Before):**
Agent evaluates all Upcoming applications, completes Day 0 scoring, community assessment, governance review, blocker detection. Reports published to `cncf_toc/reports/{date}-sandbox-review/`. Recommendations posted to tracking issue.

**Meeting Agenda (30-60 minutes):**
1. **Policy Blocker Votes (5-10 min):** Motion to close flagged applications, simple majority vote
2. **Eligible Application Votes (20-40 min):** Per-application summary, discussion, motion to accept/defer, vote
3. **Wrap-up (5 min):** Confirm Project Board updates, assign comment posting, note follow-ups

**Post-Meeting:** Update tracking issue with vote results, update Project Board #14, post comment templates, publish decisions.

**TOC Role:** Review prepared evaluations, ask clarifying questions, discuss concerns, vote on motions. Agent handles all pre-meeting technical review and scoring.
