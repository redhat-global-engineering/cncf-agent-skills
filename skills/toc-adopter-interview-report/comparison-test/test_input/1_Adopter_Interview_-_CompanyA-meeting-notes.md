**\[Status: WIP revisiting the meeting notes\]**

**\[Note: the adopter prefers to remain anonymous, this file is only shared among TOC members\]**

**Meeting Time:** Sept. 30th, 2025

**Meeting Record:** TBA

**Attendees:**

TOC: ReviewerA, TOC Sponsor of ProjectD

Adopter: PersonA, \<Job Title\>, CompanyA

## About the Adopter interview

The intent of the interview is to ascertain the maturity and adoption of the ProjectD by adopters of the project. It's OK to be public or private.

TOC will record raw notes here, then the notes will be cleaned up and shared with you for your review, correction, and final approval. Once approved, they'll go into ProjectD's due diligence document.

The adopter prefers remain anonymous

## **Organization Intro**

### Can you give us an overview of your organization and what it does?

\<Answer from the adopter\>

CompanyA is a global technology company operating a range of content platforms and applications, including [Product-removed], [Product-removed], and [Product-removed]. The company focuses on using AI-driven recommendation systems, large-scale infrastructure, and distributed systems to deliver personalized content to users worldwide.

补充：从内部的环境迁移到云上，整个过程比较长，差不多2年的时间，过程中镜像中心在内部，通过专线与云上连接，带宽受限，需要一个p2p的方案

原本已经有个p2p的方案

迁移原因：

1\. CloudPlatformA对外服务用的Dragonfly

2\. 原本私有实现不是云原生的部署方案，而Dragonfly是有helm chart，并且有CloudPlatformA团队维护保障

需求二，拉镜像的同时需要拉取配置文件，在迁移过程中也是依赖专线（对象存储在内部环境）。 =\>做了一个SDK通过Dragonfly拉取配置文件

带宽以及配置文件对专线的带宽消耗最终下降到了10%左右

## **Motivation**

### Compared with other products in this space (proprietary and open), what drew you to the project?

\<Answer from the adopter\>

We needed a high-performance, cloud-native image distribution system that scales with our large containerized environments. ProjectD stood out due to its peer-to-peer (P2P) image distribution model, CNCF backing, and proven track record in large-scale production environments. Compared to proprietary solutions, ProjectD offered greater flexibility and community support.

当时两个选项，1. 自研方案，2. ProjectD

两个原因：

1\. CloudPlatformA官方方案是Dragonfly而且是云原生的方式，有CloudPlatformA团队提供支持，运维成本方面自研方案不够云原生

2\. 两个方案性能差距不是特别大

## **Usage Scenario**

### 1. How long has your organization used the project?

\<Answer from the adopter\>

We have used ProjectD for more than two years in production environments.

CloudPlatformA上线比较早，大约是在2021、2022年期间

内部使用是从2023年开始

### 2. What were the main motivations to adopt the project and which key features do you use today?

\<Answer from the adopter\>

Our main motivation was to accelerate large-scale image distribution across clusters while reducing network overhead. In addition to container image acceleration, we also use ProjectD to accelerate file downloads within the datacenter, which improves efficiency for internal data distribution workflows. Key features we rely on today include peer-to-peer distribution, image and file preheating, and seamless integration with Kubernetes workloads.

1\. Dragonfly与镜像中心的集成，以及与containerd的集成比较好

2\. 提供proxy的方式帮助加速文件的分发，有点类似CDN的能力

### 3. What is the current level of usage (pre-production, production) and scale?

\<Answer from the adopter\>

ProjectD is fully in production, supporting thousands of nodes and powering container delivery in multiple clusters globally.

在"CompanyA内部整体业务上云项目"中，有7\~8个生产集群，每个集群\~500节点

### 4. What version is used and what is your update cadence with the project?

\<Answer from the adopter\>

We primarily run the latest stable 2.x releases, upgrading every 6--9 months depending on feature stability and compatibility.

出于稳定性的考虑，生产环境不主动升级，如果有稳定性的修复、大的性能提升会升级

比如最近的rust的版本，会评估升级的收益，升级的成本

df get对df daemon的cpu降幅能达到多少

之前做过一次升级，是由于一个bug的修复：scheduler的问题，在滚动升级过程中会出现一段时间内节点无法被发现

### 5. Can you walk me through what your experience was in either adopting it outright or integrating it with your existing services and applications? What challenges did you experience with the project? 

\<Answer from the adopter\>

Integration was smooth with Kubernetes. we deploy dfdeamon as daemonset on each node, and pod on the node can download through P2P through hostIP, we use a Env variable to tell the application if it can use P2P, so it can choose to download through projectd or directly. The main challenges were tuning peer bandwidth limits, monitoring P2P health

与镜像中心的集成比较丝滑

对文件分发的加速，有与内部系统的集成：

当时考虑两种方案，1)中心式部署，2）daemonset方式部署

最终采用业务容器、环境变量开关，告诉业务容器可以通过Dragonfly下载文件。应用用可以通过环境变量通过hostIP下载文件

整个过程落地得比较快

### 6. Did you find the information in the repo or the project docs valuable to your implementation? If so, where did you find the information and what specifically was useful?

\<Answer from the adopter\>

Yes, the quick-start guides and architectural diagrams were very useful. We also relied on deployment manifests and configuration examples from the official docs.

部署方案一开始是参考的社区文档。随着对项目的熟悉，后面更多看代码。

文档可以帮助用户很容易上手和尝试部署。

不过对于深度使用的部署配置、性能调优，主要还是看代码，以及进行性能测试。

社区有提供benchmark，不过实际落地之前还是会自己压测评估

### 7. Has your implementation of the project provided measurable value? Such as reducing manual activities, faster integrations, supported federation/multi-cloud, ease of use, cost savings, etc.

\<Answer from the adopter\>

Yes --- we achieved faster container startup times, reduced cross-region traffic

1\. 保证了业务上云的稳定性，解决了专线带宽受限的问题，在当时带宽不足的情况下，解决了项目的痛点

2\. 带宽的收益大致有百分之十几到百分之二十几

### 8. If the project were to be archived now or in the future, what level of difficulty would your organization experience to remove it from your environments? If that were to happen, would you fork and continue its development internally?

\<Answer from the adopter\>

We would likely fork and continue development internally

会跟着CloudPlatformA的策略来走。如果CloudPlatformA会继续提供Dragonfly的支持，就会继续使用 ------ 当前CloudPlatformA也做了一些对Dragonfly的定制

整体原则还是业务优先的策略。

Dragonfly的方案的好处是对业务没有太大的侵入性，都是通过http proxy的方式代理下载，如果要替换，对业务影响可控。

### 9. Do you have any future plans regarding the project? More involvement, feature requests, expansion, etc.

\<Answer from the adopter\>

Yes, we plan to expand ProjectD usage to more regions and explore contributing back improvements for observability and performance tuning.

一直在社区有做贡献

比如rust版本，有参与贡献

功能需求，可观测性可以提升，当前在大规模部署场景下还有些指标需要添加

跨集群的支持，CompanyA是小规格多集群特点。Dragonfly当前需要每个集群都部署一套，运维成本比较高，重复部署Dragonfly和监控。希望后面可以有更好的方案。

## Community and Project Perception

### 1. What is your perception in terms of the project's:

- Community openness

- Governance

- Community growth potential

- Maintainer diversity and ladder

- Maintainer response

\<Answer from the adopter\>

The project has a healthy governance model under CNCF. The community is open and welcoming, with responsive maintainers. We see good growth potential, though increasing maintainer diversity would strengthen long-term sustainability.

1\. 多样性方面，CompanyA、CompanyB、CompanyC在这个项目上有贡献，还有向CompanyD在nydus项目有贡献

社区的issue等活跃度比较高

2\. maintainer 响应速度：除了issue之外，像ChatAppA群、slack等渠道做为补充，maintainer会比较及时响应问题

3\. Governance参与得不是很多，能看到有新的maintainer加入，以及不活跃的maintainer移除

### 2. Did you need to engage with the community members or maintainers? If so, what was the context of the engagement, which communication channels did you use and did it reach an acceptable outcome?

\<Answer from the adopter\>

Yes --- we raised issues and PRs on GitHub, and also engaged via Slack. Responses were timely and outcomes acceptable.

如前面提到升级过程中遇到的bug，当时就与社区的maintainer联系，提供了日志等协助问题定位，在大约两三天内就得到了问题修复的新版本。

### 3. How are you participating in the project community?

\<Answer from the adopter\>

Primarily through bug reports, feature requests, and occasional code contributions. We also share feedback from production usage.

通常会在github上提交issue或者PR，以及参与code review，日常的提问等比较多在ChatAppA群中讨论

## Project Strengths

### In your opinion, what are the overall strengths of the project?

\<Answer from the adopter\>

peer-to-peer efficiency, CNCF governance, and active community support. ProjectD solves a very real bottleneck in container image and content distribution

1\. Dragonfly的架构比较干净（比较清晰）

2\. 部署方案更偏云原生，所有组件通过helm chart部署

3\. 与镜像中心的集成，比较容易，开箱即用

4\. 提供了周边能力配套，比如子项目Nydus，CompanyA也在使用。Dragonfly与nydus的集成也非常好

## Project Improvements

### 1. Is there something you feel that holds the project back from reaching its ultimate potential? 

\<Answer from the adopter\>

I believe that graduating within CNCF would help ProjectD gain wider visibility and credibility. This recognition would encourage more users and organizations to adopt the project, accelerating community growth and ecosystem integration.

可以提供更多的用户场景，当前更多在镜像下载的场景。比如最近社区在探索模型分发、image volume等

像我们在使用的文件分发的场景，其实都可以使用Dragonfly

比如AI模型的分发，模型文件比较大，其实可以做一些集成

### 2. In your opinion, what can the project do better?

\<Answer from the adopter\>

Improve observability (metrics and tracing), and provide more use case

可观测性维度，可以多加一些观测指标

在用户使用场景方面需要丰富，让更多用户知道在哪些场景中可以使用Dragonfly，给用户更多的启发

## Maturity Level Survey

*The following set of questions goes beyond the scope of the specific project adoption. Their goal is to benefit from having access to CNCF project adopters and survey their understanding of the CNCF project maturity levels and any reliance on their meaning for decision making.*

### 1. Do you feel you have a good understanding on the meaning of each maturity level for CNCF projects?

\<Answer from the adopter\>

Yes, we have a clear understanding of sandbox, incubating, and graduated levels.

对GA的项目比较放心

### 2. Is there information missing regarding the meaning of each different level?

\<Answer from the adopter\>

The definitions are clear, but case studies/examples of how maturity levels impact adopters would be helpful.

对CompanyA来说，能上生产的前提是GA的项目，或者自己能够熟悉掌握(维护)的项目

sandbox和incubation都会比较谨慎

### 3. Do you rely on those levels internally in any way, and if yes how?

\<Answer from the adopter\>

Yes --- maturity levels influence our adoption decisions. Graduated projects are preferred for production-critical workloads, while sandbox projects are tested in limited pilots.

不会直接依赖成熟度级别，还是会对项目做额外的评估，会看代码是否维护度比较高

对于GA的项目，使用起来会更放心一些，对于sandbox或者incubating的项目

比如yoki，技术方向上面用rust实现开销小，测试覆盖比较齐全。在使用中也有遇到bug，遇到bug本身是可以接受的，重点是遇到bug后自己能够解决，而不是完全依赖社区。
