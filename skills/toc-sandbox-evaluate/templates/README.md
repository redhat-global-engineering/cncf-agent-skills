# Sandbox Evaluation Comment Templates

Pre-written comment templates for CNCF sandbox application review, designed for both **manual TOC use** and **future automation**.

---

## Auto-Close Templates

Use these when applications fail critical criteria and should be closed immediately.

### 1. `auto-close-gpl-license.md`
**When:** Project has GPL/LGPL/AGPL license  
**Action:** Auto-close, redirect to Apache 2.0 relicensing or exception process  
**Variables:** `{{project_name}}`, `{{license_type}}`, `{{repo_url}}`  
**Automation Ready:** ✅ Yes

### 2. `auto-close-unsigned-ca.md`
**When:** Contribution agreement not signed  
**Action:** Pause review until CA signed  
**Variables:** `{{project_name}}`, `{{issue_number}}`  
**Automation Ready:** ✅ Yes

### 3. `auto-close-insufficient-momentum.md`
**When:** Community momentum score < 30/100  
**Action:** Close with "build community and reapply in 6-12 months"  
**Variables:** `{{project_name}}`, `{{momentum_score}}`, `{{contributors}}`, `{{commits_3mo}}`, `{{stars}}`, `{{adopters}}`  
**Automation Ready:** ✅ Yes (variables from agent scoring)

### 4. `auto-close-trademark-violation.md`
**When:** Project name violates CNCF/LF trademark policy  
**Action:** Close, redirect to renaming or permission process  
**Variables:** `{{project_name}}`, `{{violation_type}}`, `{{trademark_holder}}`  
**Automation Ready:** ✅ Yes

### 5. `auto-close-reference-architecture.md`
**When:** Submission is org-specific implementation, not reusable project  
**Action:** Close, redirect to TAB Reference Architectures  
**Variables:** `{{project_name}}`, `{{organization}}`, `{{pattern_detected}}`  
**Automation Ready:** ✅ Yes

---

## Review Process Templates

Use these during active TOC review for manual responses.

### 6. `review-request-more-info.md`
**When:** Application incomplete or missing critical information  
**Action:** Request additional details, pause review  
**Variables:** `{{project_name}}`, `{{missing_items}}`  
**Automation Ready:** ⚠️ Partial (missing_items requires human judgment)

### 7. `review-approved-next-steps.md`
**When:** Application approved via gitvote  
**Action:** Provide onboarding checklist and next steps  
**Variables:** `{{project_name}}`, `{{gitvote_url}}`, `{{toc_sponsor}}`  
**Automation Ready:** ✅ Yes

---

## Usage Guide

### Manual Use (Current)

1. **Identify the scenario** (e.g., unsigned CA, GPL license, insufficient momentum)
2. **Select the appropriate template** from the list above
3. **Replace variables** with project-specific values:
   - `{{project_name}}` → actual project name
   - `{{momentum_score}}` → actual score from agent evaluation
   - etc.
4. **Review and customize** — templates are starting points, adjust tone/details as needed
5. **Post as GitHub comment** on the sandbox application issue

### Future Automation

**Phase 1 (Manual with Agent Assist):**
- Agent evaluates application
- Agent suggests appropriate template
- Human reviews, customizes, and posts

**Phase 2 (Semi-Automated):**
- Agent evaluates application
- Agent populates template variables
- Human approves and posts (one-click)

**Phase 3 (Fully Automated - Requires TOC Approval):**
- Agent evaluates application
- Agent auto-posts comments for critical failures only:
  - Unsigned CA (pauses review, not closing)
  - GPL license (clear policy violation)
  - Trademark violation (clear policy violation)
- Human TOC reviews before any actual issue closure

---

## Template Variables Reference

### Common Variables (All Templates)
- `{{project_name}}` — Name of the project applying

### Auto-Close Templates
- `{{license_type}}` — Detected license (e.g., "GPL-3.0", "LGPL-2.1")
- `{{repo_url}}` — GitHub repository URL
- `{{issue_number}}` — Sandbox application issue number
- `{{momentum_score}}` — Community momentum score (0-100)
- `{{contributors}}` — Number of unique contributor organizations
- `{{commits_3mo}}` — Commits in last 90 days
- `{{stars}}` — GitHub stars count
- `{{adopters}}` — Number of documented adopters
- `{{contributor_status}}`, `{{commits_status}}`, `{{stars_status}}`, `{{adopters_status}}` — ✅ or ❌
- `{{violation_type}}` — Type of trademark violation
- `{{trademark_holder}}` — Entity holding the trademark
- `{{suggested_name}}` — Alternative name suggestion
- `{{organization}}` — Organization submitting (for reference architectures)
- `{{pattern_detected}}` — Pattern indicating reference architecture

### Review Templates
- `{{missing_items}}` — Bulleted list of missing information
- `{{gitvote_url}}` — URL to gitvote issue
- `{{repo_name}}` — Repository name for GitHub setup

---

## Template Customization Guidelines

### Tone
- **Friendly and encouraging** — applicants invested significant effort
- **Clear and direct** — explain exactly what's needed
- **Constructive** — provide actionable next steps
- **Professional** — represent CNCF brand well

### Structure
1. **Thank the applicant** — acknowledge their interest
2. **Explain the issue** — what's wrong and why
3. **Provide context** — link to policies, examples
4. **Offer solutions** — actionable next steps
5. **Include resources** — links to docs, Slack channels
6. **Set expectations** — timelines, what happens next

### Do's and Don'ts

**✅ DO:**
- Link to official CNCF policies
- Provide specific examples
- Offer multiple options when possible
- Set clear timelines
- Include contact info for questions

**❌ DON'T:**
- Use harsh language or blame applicants
- Leave applicants without next steps
- Make exceptions sound impossible (they're rare, but exist)
- Forget to acknowledge effort invested
- Skip linking to relevant documentation

---

## Adding New Templates

When creating new templates:

1. **File naming:** `[category]-[scenario].md`
   - Categories: `auto-close`, `review`, `onboarding`, `followup`
   - Use kebab-case for scenario names

2. **Header format:**
   ```markdown
   <!-- Template: template-name.md -->
   <!-- Usage: When to use this template -->
   <!-- Variables: {{var1}}, {{var2}}, {{var3}} -->
   ```

3. **Include in this README:**
   - Add to appropriate section
   - Document when to use
   - List all variables
   - Mark automation readiness

4. **Test before committing:**
   - Replace all variables with sample data
   - Check links work
   - Verify tone is appropriate
   - Ensure formatting renders correctly in GitHub

---

## Template Maintenance

### Regular Reviews
- **Quarterly:** Review templates for accuracy (policies may change)
- **After policy changes:** Update affected templates immediately
- **Based on feedback:** Iterate based on applicant/TOC feedback

### Version Control
- Templates are versioned with the evaluation agent (v2.x)
- Breaking changes require version bump
- Document changes in CHANGELOG-AGENT.md

### Feedback Loop
- Track which templates are most/least used
- Monitor applicant responses (confusion points)
- Iterate based on TOC member suggestions

---

## Automation Roadmap

### Phase 1 (Current): Manual with Agent Assist
- ✅ Agent evaluates applications
- ✅ Agent generates evaluation reports
- ✅ Templates available for manual use
- ⏸ Human copies template and posts

### Phase 2 (Q3 2026): Semi-Automated
- Agent populates template variables
- Human reviews in UI, approves with one click
- Agent posts on behalf of human
- All posts attributed to agent ("on behalf of @toc-member")

### Phase 3 (Q4 2026): Selective Auto-Posting
- Agent auto-posts for clear policy violations:
  - Unsigned CA (pauses review only)
  - GPL license (policy violation)
  - Trademark violation (policy violation)
- Human TOC approves auto-posting scope
- Agent logs all actions for TOC review

### Phase 4 (2027): Full Automation (Requires TOC Vote)
- Agent handles full lifecycle for auto-close cases
- Human TOC reviews weekly digest
- Human can override any agent decision
- Agent learns from TOC overrides

---

## Related Documentation

- **Agent Implementation:** `../evaluate.py`
- **Agent Spec:** `../SKILL.md`
- **Evaluation Criteria:** `../../AGENT-IMPROVEMENTS.md`
- **Policy References:**
  - [CNCF Sandbox Process](https://github.com/cncf/toc/blob/main/process/sandbox.md)
  - [CNCF License Policy](https://github.com/cncf/foundation/blob/main/policies-guidance/allowed-third-party-license-policy.md)
  - [CNCF Trademark Guidelines](https://www.cncf.io/brand-guidelines/)
  - [Linux Foundation Trademark Usage](https://www.linuxfoundation.org/trademark-usage)

---

**Maintainer:** CNCF TOC  
**Last Updated:** 2026-06-19  
**Version:** v2.2
