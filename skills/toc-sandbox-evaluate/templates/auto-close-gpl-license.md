<!-- Template: auto-close-gpl-license.md -->
<!-- Usage: Application has GPL/LGPL/AGPL license -->
<!-- Variables: {{project_name}}, {{license_type}}, {{repo_url}} -->

Thank you for your interest in CNCF Sandbox!

Unfortunately, this application cannot proceed as submitted because **{{project_name}}** uses a **{{license_type}} license**, which is not compatible with CNCF requirements.

## CNCF License Policy

CNCF projects must use **Apache 2.0** as their primary license. Per the [CNCF allowed-third-party-license-policy](https://github.com/cncf/foundation/blob/main/policies-guidance/allowed-third-party-license-policy.md):

- **Required:** Apache 2.0 for main project code
- **Allowlist for dependencies:** MIT, BSD-2/3-Clause, ISC, and [others](https://github.com/cncf/foundation/blob/main/policies-guidance/allowed-third-party-license-policy.md#allowlist)
- **Not permitted:** GPL, LGPL, AGPL licenses require Governing Board exception (rarely granted)

## Next Steps

**Option 1: Re-license to Apache 2.0**
1. Obtain agreement from all copyright holders
2. Replace LICENSE file with Apache 2.0
3. Add SPDX headers to source files: `// SPDX-License-Identifier: Apache-2.0`
4. Reapply to CNCF Sandbox

**Option 2: Request License Exception**
If relicensing is not feasible, you may request a Governing Board exception, though these are **rarely granted** for GPL-family licenses:
1. File exception request via [CNCF Service Desk](https://cncfservicedesk.atlassian.net/servicedesk/customer/portal/1)
2. Provide justification for GPL requirement
3. Note: eBPF programs under GPL 2.0 have a [blanket exception](https://github.com/cncf/foundation/blob/main/policies-guidance/allowed-third-party-license-policy.md#exceptions)

## Resources

- [CNCF Sandbox Guidelines](https://github.com/cncf/toc/blob/main/process/sandbox.md)
- [License Policy](https://github.com/cncf/foundation/blob/main/policies-guidance/allowed-third-party-license-policy.md)
- [How to Relicense](https://opensource.guide/legal/#changing-your-projects-license)

**Closing this issue.** Please reapply once the license has been updated to Apache 2.0.

---
*This is an automated message based on CNCF license policy. For questions, please reach out via [CNCF Slack #toc](https://cloud-native.slack.com/archives/C0MP69YHP).*
