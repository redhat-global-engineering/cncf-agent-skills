# Reference Architecture vs Reusable Project

**IMPORTANT:** CNCF Sandbox accepts **reusable open source projects**, not organization-specific implementations.

## What is a Reference Architecture?

A **reference architecture** is an organization-specific implementation that demonstrates cloud native patterns but is NOT designed for external adoption:
- Company-specific platform (e.g., "ZEISS Order Fulfillment", "Allianz Direct Platform")
- Internal tooling with proprietary business logic
- Deployment patterns tailored to one organization
- Business process implementations (order management, billing, CRM)

**These belong in CNCF TAB Reference Architectures:** https://architecture.cncf.io/

## What is a Reusable Project?

A **reusable project** provides generic capabilities that ANY organization can adopt:
- Generic capabilities (e.g., "Kubernetes", "Prometheus", "Argo")
- Designed for external users, not just internal use
- Solves a broad cloud native problem
- No organization-specific business logic

**These belong in CNCF Sandbox/Incubation/Graduation**

## Auto-Close Detection Criteria

The agent auto-closes applications with these patterns:

**Organization-Specific Language:**
- "internal platform", "our platform", "our implementation"
- "company platform", "corporate", "proprietary", "custom platform"
- "in-house", "bespoke"

**Business Process Language:**
- "order fulfillment", "supply chain", "inventory management"
- "billing system", "customer portal", "sales platform"
- "manufacturing", "procurement", "CRM"

**Organization Name in Title:**
- Company suffixes: "Corp", "Inc", "Ltd", "GmbH", "LLC"
- Business descriptors: "Solutions Platform", "Systems Platform"

## Examples

**Reusable (Sandbox appropriate):**
- **Kubernetes** -- Generic container orchestration
- **Prometheus** -- Generic monitoring solution
- **Argo** -- Generic workflow engine
- **CozyStack** -- Generic bare metal cloud platform (not tied to one company)

**Reference Architecture (TAB appropriate):**
- **ZEISS Order Fulfillment** -- ZEISS-specific optical manufacturing implementation
- **Allianz Direct Platform Engineering** -- Allianz-specific insurance platform
- **Adobe Service Delivery Foundation** -- Adobe-specific cell architecture
- **Flipkart Chaos Engineering Platform** -- Flipkart-specific resilience testing

If flagged as reference architecture, recommend:
1. Submit to CNCF TAB: https://architecture.cncf.io/
2. Extract generic components into separate reusable projects
3. Reapply to Sandbox with the generic components only
