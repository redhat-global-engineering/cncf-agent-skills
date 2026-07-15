# ProjectD Adopter Interview - CompanyA

**[Status: waiting for adopter's review]**

**[Note: the adopter prefers to remain anonymous, this file is only
shared among TOC members]**

**Meeting Time:** Sept. 30th, 2025

**Meeting Record:** Since the adopter prefers to remain anonymous, the meeting is not recorded.

**Attendees:**

TOC: ReviewerA, TOC Sponsor of ProjectD

Adopter: PersonA, Engineer, CompanyA

## About the Adopter interview

The intent of the interview is to ascertain the maturity and adoption of
the ProjectD by adopters of the project. It's OK to be public or
private.

TOC will record raw notes here, then the notes will be cleaned up and
shared with you for your review, correction, and final approval. Once
approved, they'll go into ProjectD's due diligence document.

**The adopter prefers remain anonymous**.

## **Organization Intro**

### Q001: Can you give us an overview of your organization and what it does?

<!--Answer from the adopter-->

CompanyA is a global technology company operating a range of content platforms and applications, including [Product-removed], [Product-removed], and [Product-removed]. The company focuses on using AI-driven recommendation systems, large-scale infrastructure, and distributed systems to deliver personalized content to users worldwide.

Within the organization's infrastructure, ProjectD plays a critical role in the cloud migration initiative. The interviewee's team adopted ProjectD during a multi-year cloud migration project that moved internal workloads from on-premise data centers to CloudPlatformA (CompanyA's cloud platform). This migration process lasted approximately two years.

The primary technical challenge was bandwidth constraint: During this period, the container registry remained in the internal data center and was connected to the cloud environment via a dedicated network link with limited bandwidth (less than 20 Gbps). When cloud-based applications pulled container images, they frequently saturated this dedicated link, creating a critical requirement for P2P distribution.

Beyond container images, ProjectD also addresses configuration file distribution. These files are stored in object storage and required during application startup. Similar to images, they relied on the same bandwidth-constrained dedicated link, which could be saturated when thousands of applications started simultaneously.

## **Motivation**

### Q002: Compared with other products in this space (proprietary and open), what drew you to the project?

<!--Answer from the adopter-->

The organization evaluated two main P2P solutions: an internal HTTP P2P system and ProjectD. While performance testing showed comparable results between the two options, ProjectD was selected for two primary reasons:

1. Enterprise Support and Maintenance: CloudPlatformA's official production offering used ProjectD, providing enterprise support and maintenance guarantees for the interviewee's team. This provided confidence in long-term stability and issue resolution.

2. Cloud-Native Deployment Model: ProjectD offered a cloud-native deployment approach using Helm Charts, whereas the internal solution required manual deployment scripts and resulted in higher operational overhead. The cloud-native deployment model significantly reduced operational costs and complexity for the team, enabling faster rollout and easier maintenance.

## **Usage Scenario**

### Q003: 1. How long has your organization used the project?

<!--Answer from the adopter-->

ProjectD has been used in production at CompanyA for approximately 3-4 years. CloudPlatformA launched it as an official product offering around 2021-2022, marking the beginning of production usage within the broader organization. The interviewee's team's cloud migration project began using ProjectD in 2023.

### Q004: 2. What were the main motivations to adopt the project and which key features do you use today?

<!--Answer from the adopter-->

The main motivations were:

1. Accelerating Large-Scale Distribution: To accelerate large-scale image distribution across clusters while reducing network overhead caused by bandwidth limitations on the dedicated link between on-premise data centers and cloud environments.

2. Reducing Bandwidth Costs: To control bandwidth consumption on the constrained dedicated network link and prevent saturation during peak deployment periods.

The team currently uses two key features:

- Container Registry Integration: Seamless integration with containerd, enabling image pulling through ProjectD's registry mirror capability. This provides transparent acceleration for all container workloads.

- HTTP Proxy-Based File Distribution: Acceleration for configuration files during application startup. Containers download configuration files from object storage through ProjectD, which functions as an internal CDN. The team developed a custom SDK that uses environment variables to enable applications to download files via ProjectD through the host IP address, maintaining minimal impact on application code.

### Q005: 3. What is the current level of usage (pre-production, production) and scale?

<!--Answer from the adopter-->

ProjectD is fully deployed in production environments.

In terms of scale, for the cloud migration project specifically, the deployment spans 7-8 production Kubernetes clusters, with each cluster containing approximately 500 nodes, supporting thousands of nodes overall.

### Q006: 4. What version is used and what is your update cadence with the project?

<!--Answer from the adopter-->

The team is currently running ProjectD stable 2.x releases in production.

The internal update cadence follows a cost-benefit analysis approach, prioritizing production stability. Upgrades are performed only when necessary, such as for critical bug fixes or significant performance improvements. Any upgrade decision requires justification to leadership, including clear documentation of benefits and costs.

Upgrade History:

The team has performed one production upgrade to address a scheduler bug that occurred during rolling updates. The issue involved Redis cache records that prevented new StatefulSet pods from being discovered properly when nodes restarted. After reporting the issue to the community with logs and reproduction steps, the maintainers provided a fixed version within 2-3 business days, allowing the team to quickly apply the patch and resolve the production issue.

Beyond critical fixes, the team evaluates potential upgrades based on measurable performance gains, such as CPU reduction from the Rust-based dfdaemon implementation.

### Q007: 5. Can you walk me through what your experience was in either adopting it outright or integrating it with your existing services and applications? What challenges did you experience with the project?

<!--Answer from the adopter-->

The overall adoption experience was smooth and straightforward, focused on maximizing deployment efficiency and minimizing integration cost.

Integration Experience:

- Container Image Distribution: Integration with Kubernetes for container image distribution was straightforward and required minimal effort, as this use case is well-established and widely documented.

- Configuration File Distribution: For the configuration file distribution use case, the team considered two deployment approaches: a centralized proxy cache service with load balancing, or leveraging the existing DaemonSet deployment of dfdaemon already in place for image distribution. The team chose the DaemonSet approach to avoid deploying additional infrastructure.

Implementation Approach:

The implementation uses environment variables and webhooks to signal to application containers whether ProjectD is available. Applications use a custom SDK that detects the environment variable and downloads files through the node's dfdaemon via host IP. This approach minimized application changes, as it uses standard HTTP proxy patterns without requiring applications to configure specific centralized IP addresses. The deployment was completed quickly with this design.

### Q008: 6. Did you find the information in the repo or the project docs valuable to your implementation? If so, where did you find the information and what specifically was useful?

<!--Answer from the adopter-->

Yes, the documentation is highly valuable, particularly for initial deployment and onboarding.

Initial Deployment Phase:

The quick-start guides and architectural diagrams were valuable for initial deployment and onboarding. The official documentation, deployment manifests, and configuration examples helped the team get ProjectD up and running quickly.

Production Deployment Phase:

However, as the team's understanding deepened and moved toward production deployment, they increasingly relied on source code review rather than documentation alone. For advanced use cases such as deployment configuration tuning and performance optimization, the team conducted code analysis and independent performance testing. While the community provides benchmark data, the team performed its own stress testing before production deployment to validate performance under their specific workload conditions.

### Q009: 7. Has your implementation of the project provided measurable value? Such as reducing manual activities, faster integrations, supported federation/multi-cloud, ease of use, cost savings, etc.

<!--Answer from the adopter-->

Yes, ProjectD has delivered significant and measurable value across both operational stability and cost savings:

1. Ensuring Operational Stability: ProjectD was critical to the success of the cloud migration project by ensuring operational stability during the migration period. It effectively addressed the dedicated link bandwidth constraint problem, which was a major pain point when bandwidth was insufficient. Without ProjectD, the migration project would have faced significant delays and reliability issues.

2. Direct Cost Reduction (Bandwidth Savings): The deployment reduced bandwidth consumption on the dedicated link from 100% saturation (frequently hitting the capacity limit and causing application performance degradation) to approximately 10% utilization. This reduction combined both container image and configuration file traffic, delivering substantial bandwidth savings and associated cost reduction.

### Q010: 8. If the project were to be archived now or in the future, what level of difficulty would your organization experience to remove it from your environments? If that were to happen, would you fork and continue its development internally?

<!--Answer from the adopter-->

Difficulty of Removal:

The organization's strategy would follow CloudPlatformA's approach. If CloudPlatformA continues to support and maintain ProjectD (including the customizations they have developed), the team would continue using it.

If the project became unmaintainable due to unresolved bugs or lack of community support, the team would prioritize business continuity and evaluate alternative solutions.

Migration Feasibility:

However, ProjectD's design minimizes business impact during replacement because it uses HTTP proxy patterns without deep integration into application code. As long as the protocol remains consistent, migrating to an alternative solution would be manageable with controlled impact on business operations.

### Q011: 9. Do you have any future plans regarding the project? More involvement, feature requests, expansion, etc.

<!--Answer from the adopter-->

The plan is to maintain active collaboration in the community, including participation in the Rust version development.

Two key feature requests have been identified:

1. Enhanced Observability: Additional metrics for large-scale deployments. The team has already added custom metrics internally to address gaps in monitoring capabilities. The team would like to see these observability enhancements contributed back to the community.

2. Improved Multi-Cluster Support: CompanyA operates many small-to-medium clusters, and currently each cluster requires a separate ProjectD deployment along with dedicated monitoring infrastructure. This creates operational overhead. The team would like to see federation capabilities that simplify management across multiple clusters and reduce the need for redundant deployments.

## Community and Project Perception

### Q012: 1. What is your perception in terms of the project's:

* Community openness
* Governance
* Community growth potential
* Maintainer diversity and ladder
* Maintainer response

<!--Answer from the adopter-->

- Community Openness and Governance: The project demonstrates healthy governance under CNCF. The community is open and welcoming with responsive maintainers and good growth potential.

- Maintainer Diversity: Maintainer diversity includes contributors from CompanyA, CompanyB, CompanyC, and CompanyD (observed contributing to the Nydus sub-project). Issue activity is high based on GitHub notifications.

- Maintainer Response: Maintainer response speed is strong. Beyond GitHub issues, the community maintains active communication channels via ChatAppA and Slack where maintainers provide near real-time responses.

- Governance Practices: The team has observed governance practices including onboarding new maintainers and removing inactive ones, though the respondent has limited direct participation in governance activities.

### Q013: 2. Did you need to engage with the community members or maintainers? If so, what was the context of the engagement, which communication channels did you use and did it reach an acceptable outcome?

<!--Answer from the adopter-->

Yes, the team has engaged with the community members and maintainers on multiple occasions. The community has consistently responded promptly and constructively, leading to acceptable outcomes. The team primarily uses GitHub Issues, ChatAppA Group, and Slack for communication.

Example of Engagement:

The team engaged with maintainers when encountering the scheduler bug during rolling updates. After reporting the issue with logs and reproduction steps, the maintainers provided a fixed version within 2-3 business days, demonstrating responsive and effective community support. Engagement occurs primarily through GitHub issues and pull requests, with urgent matters escalated through Slack or ChatAppA for faster response.

### Q014: 3. How are you participating in the project community?

<!--Answer from the adopter-->

The team participates in the community through multiple channels:

- GitHub Engagement: The team participates primarily through bug reports, feature requests, and code contributions via GitHub pull requests. They also perform code reviews when familiar with specific modules that have incoming merge requests.

- Community Group Discussions: Day-to-day questions and discussions typically occur in the ChatAppA community group, which provides real-time communication with maintainers and other community members.

## Project Strengths

### Q015: In your opinion, what are the overall strengths of the project?

<!--Answer from the adopter-->

ProjectD demonstrates several key strengths:

1. Clean and Clear Architecture: The system consists of three core components (manager, scheduler, dfdaemon) plus Redis and RDS for manager state, making the system easy to understand and operate.

2. Cloud-Native Deployment Model: All components are deployable via Helm Charts, simplifying operations and reducing deployment complexity.

3. Seamless Integration: Integration with container registries is easy to configure and works out-of-the-box, requiring minimal effort to get started.

4. Strong Ecosystem Integration: Particularly with Nydus, which the team also uses in production. The integration between ProjectD and Nydus works very well and provides additional value for container image optimization.

5. Comparable Performance: Performance is comparable to other P2P solutions in the space, though the differences are not significant. The key differentiator is stability and ease of operation rather than raw performance.

## Project Improvements

### Q016: 1. Is there something you feel that holds the project back from reaching its ultimate potential?

<!--Answer from the adopter-->

Strategic Adoption & Influence:

ProjectD could expand beyond its current primary use case of container image distribution. While the community is exploring new scenarios such as AI model distribution and image-service integration, broader use case documentation would help users understand where else ProjectD can add value.

For example, file distribution scenarios similar to what the team implemented, or AI model distribution where large file sizes create similar challenges, represent opportunities where ProjectD could be applied. Providing comprehensive best practice case studies that clearly demonstrate a successful evolutionary path---from a small-scale pilot to full-scale production use---would significantly accelerate broader adoption.

Visibility and Credibility:

Graduating within CNCF would help increase visibility and credibility, encouraging broader adoption and helping more organizations understand the value ProjectD can bring to their infrastructure.

### Q017: 2. In your opinion, what can the project do better?

<!--Answer from the adopter-->

Two primary improvement areas:

1. Enhanced Observability: Additional key metrics for production deployments, particularly for large-scale environments. The current metrics coverage could be expanded to provide better visibility into system performance, P2P efficiency, and potential bottlenecks.

2. Richer Use Case Documentation: More diverse scenarios and examples beyond container image distribution would help users understand how to apply ProjectD to different file distribution challenges and inspire new applications of the technology. This would include:
    - Detailed case studies showing migration paths from small pilot to large-scale production
    - Integration patterns with AI/ML workflows for model distribution
    - Best practices for multi-cluster deployments
    - Performance tuning guides for different workload patterns

## Maturity Level Survey

*The following set of questions goes beyond the scope of the specific
project adoption. Their goal is to benefit from having access to CNCF
project adopters and survey their understanding of the CNCF project
maturity levels and any reliance on their meaning for decision making.*

### Q018: 1. Do you feel you have a good understanding on the meaning of each maturity level for CNCF projects?

<!--Answer from the adopter-->

Yes, the team has a clear understanding of the three maturity levels and how they guide adoption decisions:

- Sandbox: Early-stage projects with innovative ideas and experimental implementations
- Incubating: Projects with initial adopters, established governance, and suitability for pilot production use
- Graduated: Projects with widespread large-scale adoption, proven stability, and long-term sustainability

Graduated projects provide greater confidence for production use.

### Q019: 2. Is there information missing regarding the meaning of each different level?

<!--Answer from the adopter-->

The definitions are clear and sufficient. However, for the team's purposes, the practical distinction between Sandbox and Incubating is less meaningful in driving adoption decisions.

Production adoption decisions focus on two primary factors:

1. Whether a project is Graduated, providing confidence through widespread adoption and proven stability
2. Whether the team has sufficient internal expertise to maintain the project themselves, enabling self-sufficiency regardless of community support

The team relies less on maturity level designations alone and more on these practical considerations when making technology choices.

### Q020: 3. Do you rely on those levels internally in any way, and if yes how?

<!--Answer from the adopter-->

Yes, maturity levels influence but do not solely determine adoption decisions. The team applies a balanced evaluation approach:

Adoption Policy:

Graduated projects receive more confidence for production-critical workloads, but the team does not rely exclusively on maturity level. Additional evaluation includes:

- Code quality and architecture review
- Test coverage and quality
- Whether the team can maintain and troubleshoot the project independently if needed

Practical Example:

For example, the team adopted Youki (a Sandbox project) for production use because it met technical requirements (Rust implementation with low system overhead) and demonstrated high code quality with comprehensive unit and integration tests. The team accepts that bugs may occur in any project, but requires confidence that they can resolve issues independently rather than depending entirely on community support. This principle applies regardless of whether a project is Graduated or Sandbox.

The key decision factor is not the maturity level itself, but whether the project solves real business problems and whether the team has the capability to support it in production.

---

## Summary

Adopter 1 - Technology and Content Platform

The adopter started using ProjectD in production around 2021-2022 when their organization's cloud platform launched it as an official product offering. The interviewee's team began using ProjectD in 2023 as part of a multi-year cloud migration project. The primary motivation for adopting ProjectD was to address critical bandwidth constraints on the dedicated network link between on-premise data centers and cloud environments. During the cloud migration, the container registry remained in the internal data center with limited bandwidth (less than 20 Gbps), which frequently became saturated when cloud-based applications pulled container images. ProjectD was selected over an internal HTTP P2P system for two key reasons: enterprise support and maintenance guarantees from the organization's cloud platform official offering, and a cloud-native deployment model using Helm Charts that significantly reduced operational overhead compared to manual deployment scripts.

ProjectD has delivered substantial and measurable business value for the adopter. Most critically, it ensured operational stability during the cloud migration project by effectively addressing the bandwidth constraint problem. Without ProjectD, the migration would have faced significant delays and reliability issues. The deployment achieved remarkable cost savings, reducing bandwidth consumption on the dedicated link from 100% saturation (causing application performance degradation) to approximately 10% utilization. This reduction covered both container image and configuration file traffic. The adopter uses two key features: container registry integration with containerd for transparent image acceleration, and HTTP proxy-based file distribution for configuration files stored in object storage. The adoption experience was smooth, with minimal integration effort required. The team developed a custom SDK using environment variables to enable applications to download files through ProjectD while maintaining minimal impact on application code.

Looking forward, the adopter plans to maintain active collaboration in the community, including participation in Rust version development. They have identified two key areas for improvement: enhanced observability with additional metrics for large-scale deployments (the team has already added custom metrics internally), and improved multi-cluster support to reduce operational overhead across the adopter's many small-to-medium clusters. The adopter values the community's openness, responsive maintainers, and strong governance under CNCF. They engage actively through GitHub issues, ChatAppA, and Slack, with maintainers providing fixes within 2-3 business days for critical issues. The team suggests that ProjectD could expand beyond container image distribution with richer use case documentation, including detailed case studies showing migration paths from pilot to production, AI/ML workflow integration patterns, and performance tuning guides.

The adopter views ProjectD's clean architecture, cloud-native deployment model, seamless container registry integration, and strong Nydus ecosystem integration as key strengths. They believe graduating within CNCF would increase visibility and credibility, encouraging broader adoption across the industry.

September, 2025

Note: This adopter preferred to remain anonymous. The interview details are kept in a private file for CNCF TOC review.
