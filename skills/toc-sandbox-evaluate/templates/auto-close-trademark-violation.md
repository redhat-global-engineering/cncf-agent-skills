<!-- Template: auto-close-trademark-violation.md -->
<!-- Usage: Project name violates CNCF/LF trademark policy -->
<!-- Variables: {{project_name}}, {{violation_type}}, {{trademark_holder}} -->

Thank you for your interest in CNCF Sandbox!

Unfortunately, this application cannot proceed as submitted because the project name **"{{project_name}}"** conflicts with CNCF trademark policy.

## Trademark Violation Detected

**Issue:** {{violation_type}}

Per [Linux Foundation Trademark Usage Guidelines](https://www.linuxfoundation.org/trademark-usage) and [CNCF Brand Guidelines](https://www.cncf.io/brand-guidelines/), project names must not:
- Use "CNCF" as part of the project name
- Use existing CNCF project trademarks as prefixes without permission
- Imply endorsement or official affiliation without authorization

## Specific Issue: {{violation_type}}

### If your project uses "kube-" or "k8s-" prefix:
The **Kubernetes®** trademark is protected. Using "kube-" or "k8s-" as a prefix requires explicit permission from the Kubernetes trademark holders.

**Acceptable alternatives:**
- ✅ "{{suggested_name}} for Kubernetes"
- ✅ "{{suggested_name}} Kubernetes Plugin"
- ✅ "{{suggested_name}} (Kubernetes-compatible)"
- ❌ "kube-{{suggested_name}}" (requires permission)

### If your project uses other CNCF project prefixes:
Using project names like **prometheus-**, **envoy-**, **helm-**, **argo-**, **cilium-**, etc. as prefixes may violate those projects' trademarks.

**Acceptable alternatives:**
- ✅ "{{suggested_name}} for Prometheus"
- ✅ "{{suggested_name}} Helm Chart"
- ✅ "{{suggested_name}} (Envoy-compatible)"
- ❌ "prometheus-{{suggested_name}}" (requires permission)

### If your project uses "CNCF" in the name:
The **CNCF** brand is reserved for the Cloud Native Computing Foundation organization. Project names cannot include "CNCF".

**Acceptable alternatives:**
- ✅ "{{suggested_name}}" (standalone)
- ✅ "Cloud Native {{suggested_name}}" (if truly generic)
- ❌ "CNCF {{suggested_name}}"

## Next Steps

**Option 1: Rename the Project (Recommended)**
1. Choose a name that doesn't conflict with existing trademarks
2. Update project documentation, README, website
3. Reapply to CNCF Sandbox with new name

**Option 2: Obtain Permission**
If this project is officially sanctioned by {{trademark_holder}}:
1. Obtain written permission from trademark holder
2. Include permission documentation in reapplication
3. Clarify official relationship in project README

## Naming Best Practices

- Use descriptive names that reflect functionality, not affiliation
- Suffix pattern preferred: "MyTool for Kubernetes" vs "kube-mytool"
- Vendor-neutral names are best
- Avoid implying official endorsement

## Resources

- [Linux Foundation Trademark Usage](https://www.linuxfoundation.org/trademark-usage)
- [CNCF Brand Guidelines](https://www.cncf.io/brand-guidelines/)
- [Kubernetes Trademark Guidelines](https://kubernetes.io/trademarks/)
- [Choosing a Good Project Name](https://opensource.guide/starting-a-project/#naming-and-branding-your-project)

**Closing this issue.** Please reapply once the project has been renamed or permission has been obtained.

---
*This is an automated message based on CNCF trademark policy.*
