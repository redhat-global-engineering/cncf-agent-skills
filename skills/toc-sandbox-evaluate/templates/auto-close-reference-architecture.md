<!-- Template: auto-close-reference-architecture.md -->
<!-- Usage: Submission is organization-specific implementation, not reusable project -->
<!-- Variables: {{project_name}}, {{organization}}, {{pattern_detected}} -->

Thank you for your interest in sharing your cloud native implementation with the CNCF community!

After reviewing **{{project_name}}**, we've determined this is better suited for the **CNCF Technical Advisory Board (TAB) Reference Architectures** program rather than CNCF Sandbox.

## Reference Architecture vs Reusable Project

### What is a Reference Architecture?
An **organization-specific implementation** that demonstrates cloud native patterns:
- Company-specific platform (e.g., "Acme Corp Internal Platform")
- Internal tooling with proprietary business logic
- Deployment patterns tailored to one organization
- Business process implementations (order fulfillment, billing, etc.)

**Your submission:** Detected pattern: {{pattern_detected}}

### What is a Reusable Project?
A **generic capability** that ANY organization can adopt:
- Designed for external users, not just internal use
- Solves a broad cloud native problem
- No organization-specific business logic
- Generic enough for community contributions

## Why TAB Reference Architectures is Better

The [CNCF TAB Reference Architectures](https://architecture.cncf.io/) program is specifically designed for:
- Sharing organization-specific implementations
- Demonstrating real-world cloud native patterns
- Inspiring other organizations with your architecture
- Building your organization's thought leadership

**Recent examples:**
- CERN NextGen AI Scientific Computing Platform
- Adobe Service Delivery Foundation
- Allianz Direct Platform Engineering
- Swisscom Cloud Native Telco Platform

These are all **organization-specific implementations** that showcase excellent cloud native practices — just like {{project_name}}!

## How to Submit to TAB Reference Architectures

1. **Visit:** https://architecture.cncf.io/
2. **Review:** Existing reference architectures for inspiration
3. **Submit:** Your architecture via the TAB submission process
4. **Benefits:**
   - Showcase your organization's cloud native expertise
   - Inspire other organizations with your patterns
   - Build thought leadership in the CNCF community
   - No ongoing maintenance burden (unlike Sandbox projects)

## Could Parts Be Extracted?

If {{project_name}} contains **generic components** that could be useful to other organizations:

**Option 1:** Submit those components to Sandbox
- Extract generic tools/libraries
- Remove {{organization}}-specific business logic
- Package as standalone reusable projects
- Submit each component separately

**Option 2:** Open-source components separately
- Identify reusable pieces (e.g., custom operators, plugins)
- Create separate repos for generic components
- Keep {{organization}}-specific implementation in TAB reference architecture

## Examples

**✅ TAB Reference Architecture:**
- "ZEISS Order Fulfillment Platform" (optical manufacturing-specific)
- "Flipkart Chaos Engineering Platform" (Flipkart-specific resilience)

**✅ CNCF Sandbox (reusable):**
- "Kubernetes" (generic container orchestration)
- "Prometheus" (generic monitoring)
- "Argo" (generic workflow engine)

## Resources

- [TAB Reference Architectures](https://architecture.cncf.io/)
- [CNCF Sandbox Guidelines](https://github.com/cncf/toc/blob/main/process/sandbox.md)
- [TAB Submission Process](https://github.com/cncf/tag-app-delivery)

**Closing this issue.** We encourage you to submit {{project_name}} to TAB Reference Architectures where it will inspire other organizations building similar platforms!

---
*This distinction helps the CNCF community: TAB showcases real-world implementations, Sandbox incubates reusable projects.*
