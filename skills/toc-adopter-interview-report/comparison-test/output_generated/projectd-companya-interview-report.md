# ProjectD Adopter Interview Report

## Metadata

- **Project**: ProjectD
- **Adopter**: Anonymous adopter | large technology company | ANONYMOUS
- **Interview Date**: 2025-09-30
- **TOC Interviewer**: ReviewerA
- **Report Generated**: 2026-05-27
- **Confidence Score**: Not scored (Phase 4 skipped for this test)
- **Content Quality Score**: Not scored (Phase 4 skipped for this test)

---

**Section: Organization Intro**

## Q001: Can you give us an overview of your organization and what it does?

<!--Answer from the adopter-->

The adopter is a large technology company that operates major consumer content platforms and depends on large-scale distributed infrastructure. ProjectD was adopted by a team involved in a roughly two-year migration from on-premises data centers to the company's cloud platform. During that migration, the container registry and object storage remained in the internal environment and were connected to the cloud through a bandwidth-constrained dedicated link, so ProjectD was used to reduce pressure from both image pulls and startup-time configuration-file downloads.

---

**Section: Motivation**

## Q002: Compared with other products in this space (proprietary and open), what drew you to the project?

<!--Answer from the adopter-->

The organization mainly compared an internal HTTP-based P2P solution with ProjectD. The performance gap between the two options was not large, but ProjectD was selected for two reasons. First, the company's cloud platform had an official production offering based on ProjectD, which came with support and maintenance coverage. Second, ProjectD provided a more cloud-native deployment model through Helm Charts, while the internal alternative relied on more manual deployment scripts and would have created higher operational overhead.

---

**Section: Usage Scenario**

## Q003: 1. How long has your organization used the project?

<!--Answer from the adopter-->

ProjectD has been used in production across the broader organization since roughly 2021-2022, when it became part of the organization's supported cloud-platform offering. The interviewed team started using it in 2023 for its cloud-migration work. Based on that timeline, the project has seen about 3-4 years of production use inside the organization.

---

## Q004: 2. What were the main motivations to adopt the project and which key features do you use today?

<!--Answer from the adopter-->

The main motivation was to accelerate large-scale image distribution while reducing pressure on the dedicated link between the internal environment and the cloud. The team also needed to accelerate configuration-file downloads because those files were stored internally and could create the same bottleneck during large-scale application startup. In production, the team mainly relies on ProjectD's integration with the container registry and containerd for image distribution, plus HTTP proxy-based file distribution for configuration files. For the file-distribution path, the team built a custom SDK so applications can download through the node-local dfdaemon by using environment variables and host IP access with minimal application changes.

---

## Q005: 3. What is the current level of usage (pre-production, production) and scale?

<!--Answer from the adopter-->

ProjectD is fully deployed in production. In the cloud-migration project discussed in the interview, it is used across 7-8 production Kubernetes clusters, with approximately 500 nodes per cluster, which means the rollout spans thousands of nodes overall.

---

## Q006: 4. What version is used and what is your update cadence with the project?

<!--Answer from the adopter-->

The team is running stable ProjectD 2.x releases in production. It does not upgrade on a fixed calendar; instead, it upgrades only when there is a clear reason such as a critical stability fix or a significant performance improvement. One upgrade was performed to address a scheduler issue seen during rolling upgrades, where cache state in Redis caused temporary scheduler-discovery problems. After the team provided logs and reproduction details, the maintainers produced a fixed release in 2-3 business days. The team also evaluates future upgrades against measurable benefit, including possible CPU reductions from the Rust-based dfdaemon path.

---

## Q007: 5. Can you walk me through what your experience was in either adopting it outright or integrating it with your existing services and applications? What challenges did you experience with the project?

<!--Answer from the adopter-->

The adoption experience was generally smooth. Integration with the container registry was described as straightforward because that usage pattern was already mature. The more custom work was around file distribution: the team considered either a centralized proxy-cache service or reuse of the dfdaemon DaemonSet already running on each node. It chose the DaemonSet approach and used webhooks plus environment variables to tell workloads when ProjectD was available. Applications then downloaded files through host IP to the node-local dfdaemon. This kept application impact low because the integration followed standard HTTP proxy patterns and allowed the solution to be rolled out quickly.

---

## Q008: 6. Did you find the information in the repo or the project docs valuable to your implementation? If so, where did you find the information and what specifically was useful?

<!--Answer from the adopter-->

Yes. The official documentation, quick-start materials, deployment examples, and architecture diagrams were useful for onboarding and for getting the initial deployment running quickly. As the team moved from initial setup into deeper production usage, however, it relied more on source-code review and its own performance testing for configuration tuning and optimization. The community's benchmark material was useful as a reference, but the team still ran its own stress tests before production rollout.

---

## Q009: 7. Has your implementation of the project provided measurable value? Such as reducing manual activities, faster integrations, supported federation/multi-cloud, ease of use, cost savings, etc.

<!--Answer from the adopter-->

Yes. The most important value was that ProjectD helped keep the cloud-migration effort stable during the period when the dedicated link was a hard bottleneck. It removed two major sources of origin traffic—container images and configuration files—from that constrained path. The team reported that dedicated-link utilization dropped from frequent saturation to roughly 10% bandwidth utilization after ProjectD was introduced for both workloads, which delivered both operational stability and bandwidth-cost savings.

---

## Q010: 8. If the project were to be archived now or in the future, what level of difficulty would your organization experience to remove it from your environments? If that were to happen, would you fork and continue its development internally?

<!--Answer from the adopter-->

The team's response would follow the broader platform strategy used inside the company. If the company's cloud platform continued supporting its ProjectD-based offering, including existing customizations, the team would likely continue using it. If the project became difficult to maintain because bugs were not being fixed or community support disappeared, the team would prioritize business continuity and evaluate alternatives. Replacement risk was described as manageable because ProjectD is used mainly through HTTP proxy patterns and does not deeply intrude into application code, so migration to another implementation with the same protocol model would have controlled impact.

---

## Q011: 9. Do you have any future plans regarding the project? More involvement, feature requests, expansion, etc.

<!--Answer from the adopter-->

The team expects to remain active in the community and noted ongoing involvement in work around the Rust implementation. It also highlighted two feature areas for the future. First, it wants stronger observability for large-scale production use, including additional metrics beyond what is available today. Second, it wants better multi-cluster or federation-style support because the organization runs many relatively small clusters, and operating a separate ProjectD stack and monitoring setup in each cluster creates unnecessary operational cost.

---

**Section: Community and Project Perception**

## Q012: 1. What is your perception in terms of the project's: Community openness, Governance, Community growth potential, Maintainer diversity and ladder, Maintainer response?

<!--Answer from the adopter-->

The adopter's overall view of the community was positive. It described the project as open and responsive, with healthy CNCF governance and good growth potential. On diversity, the interviewee cited contributions from multiple companies, including CompanyB and CompanyC, as well as outside ecosystem signals around Nydus. Maintainer responsiveness was considered strong not only on GitHub but also in Slack and ChatAppA, where urgent questions could get near-real-time follow-up. The interviewee did not claim deep governance participation, but had observed the community bringing in new maintainers and removing inactive ones.

---

## Q013: 2. Did you need to engage with the community members or maintainers? If so, what was the context of the engagement, which communication channels did you use and did it reach an acceptable outcome?

<!--Answer from the adopter-->

Yes. The team has engaged the community through GitHub issues, pull requests, Slack, and ChatAppA. The clearest example was the scheduler issue encountered during an upgrade. The team shared logs and reproduction details with maintainers, and the community produced a fixed version within 2-3 business days. The adopter considered that outcome timely and satisfactory.

---

## Q014: 3. How are you participating in the project community?

<!--Answer from the adopter-->

The team's participation includes bug reports, feature requests, pull requests, and occasional code review on modules it knows well. For day-to-day discussion and problem solving, it also uses community chat channels, especially ChatAppA, in addition to GitHub.

---

**Section: Project Strengths**

## Q015: In your opinion, what are the overall strengths of the project?

<!--Answer from the adopter-->

The adopter highlighted several strengths: a clean architecture, a cloud-native deployment model, straightforward integration, and a useful surrounding ecosystem. In its description, ProjectD's core design is easy to reason about, with manager, scheduler, and dfdaemon as the main components plus Redis and RDS for state. The Helm-based deployment model reduces operational complexity, registry integration is close to out-of-the-box, and integration with Nydus was described as especially strong. Performance was seen as competitive with other P2P approaches, but the bigger differentiators were stability and operational simplicity.

---

**Section: Project Improvements**

## Q016: 1. Is there something you feel that holds the project back from reaching its ultimate potential?

<!--Answer from the adopter-->

The adopter sees limited visibility into broader use cases as one factor holding ProjectD back. The project is still most strongly associated with image distribution, even though the interviewee believes it also fits scenarios such as general file distribution, AI model distribution, and image-volume related workflows. Better visibility and credibility at the CNCF level would also help. The interviewee explicitly noted that graduation would likely increase awareness and make it easier for more organizations to trust and adopt the project.

---

## Q017: 2. In your opinion, what can the project do better?

<!--Answer from the adopter-->

The project could improve in two main areas. First, it could expand observability, especially with more production-grade metrics for large-scale deployments. Second, it could provide richer user-case documentation and best-practice material so users can see where ProjectD applies beyond image pulls. Practical examples around file distribution, AI model delivery, multi-cluster deployment patterns, and production evolution from pilot to large-scale rollout would be especially valuable.

---

**Section: Maturity Level Survey**

## Q018: 1. Do you feel you have a good understanding on the meaning of each maturity level for CNCF projects?

<!--Answer from the adopter-->

Yes. The interviewee said the team has a clear understanding of the main CNCF maturity levels—Sandbox, Incubating, and Graduated—and generally feels more confident using Graduated projects in production environments.

---

## Q019: 2. Is there information missing regarding the meaning of each different level?

<!--Answer from the adopter-->

The team did not describe the level definitions themselves as confusing. Its main view was that production decisions depend less on subtle wording differences between Sandbox and Incubating and more on whether a project is mature enough for business use or whether the team can operate and maintain it independently. Additional real-world case studies showing how maturity levels affect adopter decisions could still be useful.

---

## Q020: 3. Do you rely on those levels internally in any way, and if yes how?

<!--Answer from the adopter-->

Yes, but not as a standalone gate. Graduated projects receive more confidence for production-critical use, yet the team also reviews code quality, test coverage, architectural soundness, and whether it can diagnose and fix problems itself rather than depend entirely on the community. The interviewee gave Youki as an example of a Sandbox project that was still acceptable for production use because its Rust implementation had low overhead and its tests were strong. In that model, encountering bugs is acceptable as long as the team has the capability to resolve them.
