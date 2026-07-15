<!-- Template: review-approved-next-steps.md -->
<!-- Usage: Application approved via gitvote, moving to onboarding -->
<!-- Variables: {{project_name}}, {{gitvote_url}}, {{toc_sponsor}} -->

🎉 Congratulations! **{{project_name}}** has been approved for CNCF Sandbox!

## Approval Details

- **Approval Method:** TOC gitvote ([link]({{gitvote_url}}))
- **TOC Sponsor:** {{toc_sponsor}}
- **Next Phase:** Project onboarding

## Immediate Next Steps

### 1. Sign Contribution Agreement (if not already done)
- [ ] Ensure CNCF Contribution Agreement is signed
- [ ] Verify `contribution-agreement/signed` label on this issue
- [ ] Contact CNCF legal if issues: legal@cncf.io

### 2. Trademark Transfer
- [ ] Transfer project trademark to Linux Foundation
- [ ] Complete trademark assignment documentation
- [ ] CNCF staff will guide you through this process

### 3. Repository Setup
- [ ] Move repository to `github.com/cncf/{{repo_name}}` OR
- [ ] Keep in existing org with CNCF provenance (if preferred)
- [ ] Add CNCF bot access for automation
- [ ] Set up DCO checking (Developer Certificate of Origin)

### 4. Governance Requirements (if not complete)
- [ ] Add/update GOVERNANCE.md
- [ ] Add/update MAINTAINERS file
- [ ] Add CNCF CODE_OF_CONDUCT.md
- [ ] Add/update CONTRIBUTING.md
- [ ] Add SECURITY.md with vulnerability reporting

### 5. CNCF Branding
- [ ] Add CNCF Sandbox badge to README:
  ```markdown
  [![CNCF Sandbox](https://img.shields.io/badge/CNCF-Sandbox-blue)](https://www.cncf.io/projects/)
  ```
- [ ] Include "a CNCF Sandbox project" in project description
- [ ] Follow [CNCF branding guidelines](https://www.cncf.io/brand-guidelines/)

### 6. Technical Requirements
- [ ] License: Apache 2.0 (or approved alternative)
- [ ] CI/CD: Set up automated testing
- [ ] Dependency scanning: Add security scanning (e.g., Dependabot)
- [ ] SBOM generation: Consider generating Software Bill of Materials

### 7. Community Integration
- [ ] Request CNCF Slack channel: #{{project_name}}
- [ ] Add project to CNCF landscape
- [ ] Set up LFX Insights tracking
- [ ] Join CNCF mailing lists

## Onboarding Issue

An onboarding issue will be created to track these items: [PROJECT ONBOARDING] {{project_name}}

The CNCF staff will guide you through each step.

## Timeline

**Typical onboarding:** 2-4 weeks

Items marked as **required** must be completed before project is officially listed as CNCF Sandbox.

## Resources

- [CNCF Project Onboarding Guide](https://github.com/cncf/toc/blob/main/process/onboarding.md)
- [CNCF Project Template](https://github.com/cncf/project-template)
- [CNCF Landscape](https://landscape.cncf.io/)
- [LFX Insights](https://insights.linuxfoundation.org/)

## Questions?

- **Onboarding questions:** CNCF Service Desk (https://cncfservicedesk.atlassian.net/)
- **Technical questions:** [CNCF Slack #toc](https://cloud-native.slack.com/archives/C0MP69YHP)
- **Project guidance:** [CNCF Slack #maintainers-circle](https://cloud-native.slack.com/archives/C019LFTGNQ3)

Welcome to the CNCF community! 🎊

---
*Transitioning to project onboarding. An onboarding issue will track remaining items.*
