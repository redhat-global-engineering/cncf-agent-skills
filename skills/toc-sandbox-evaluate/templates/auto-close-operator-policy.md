<!-- Template: auto-close-operator-policy.md -->
<!-- Usage: Project is primarily an operator for another open source project -->
<!-- Variables: {{project_name}}, {{operated_software}}, {{upstream_project_url}} -->

Thank you for your interest in CNCF!

Projects that are primarily [Operators](https://www.cncf.io/blog/2022/06/15/kubernetes-operators-what-are-they-some-examples/) enabling another open source project to be Cloud Native should first contact that project about joining it as a subproject.

## Recommended Next Steps

1. **Contact the {{operated_software}} project** about potential donation of {{project_name}} as a subproject
   - Upstream project: {{upstream_project_url}}
   - This is the preferred path for operator projects

2. **If that isn't possible**, consider alternative foundations such as:
   - [CommonHaus](https://commonhaus.org/) - Foundation for open source projects without a natural home
   - [Software in the Public Interest (SPI)](https://www.spi-inc.org/) - Fiscal sponsor for open source projects
   - Language-based foundations (e.g., Rust Foundation, Go Foundation)

## CNCF Sandbox Guidance

Per the [CNCF Sandbox README](https://github.com/cncf/sandbox#readme):

> Projects which are primarily Operators enabling another open source project to be Cloud Native should first contact that project about joining it as a subproject. If that isn't possible, please consider alternative foundations for membership as well, such as CommonHaus, SPI, or language based foundations such as the Rust Foundation.

## Background

The CNCF TOC established this guidance to:
- Encourage operator projects to join their upstream projects (better ecosystem integration)
- Direct projects to foundations that can provide appropriate support
- Focus CNCF Sandbox on projects without natural upstream homes

**Reference:** [cncf/toc#1223](https://github.com/cncf/toc/issues/1223), [cncf/sandbox#346](https://github.com/cncf/sandbox/issues/346)

## Exceptions

If your operator provides **substantial capabilities beyond basic operations** (e.g., full solutions including exporters, controllers, plugins, and other cloud-native tooling), please note this in a comment and the TOC will reconsider.

Examples of accepted CNCF operators with substantial capabilities:
- **Rook** - Full storage orchestration platform
- **Strimzi** - Full Kafka management solution
- **CloudNativePG** - Complete PostgreSQL cloud-native solution

---

We appreciate your contribution to the cloud-native ecosystem and hope you find the right home for this project!

*This guidance is not retroactive and does not affect existing CNCF operator projects.*
