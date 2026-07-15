# Form Improvement Recommendations

The current form question "What project(s) do you specialize in?" is ambiguous — it invites applicants to list every project they've interacted with, making it impossible to distinguish maintainers from users without external verification. This drives most of the title-collecting problem.

## Current Form Fields

| Field | Problem |
|-------|---------|
| "What project(s) do you specialize in?" | Doesn't distinguish role level. Someone lists "Kubernetes, Prometheus, Envoy, Argo" whether they maintain all 4 or used all 4. |
| "Project Role(s)" | Multi-select of broad categories (Graduated Project Maintainer, Org Member, TAG Chair, etc.) — applies globally, not per project. Someone who is a maintainer of Tekton and an org member of Kubernetes checks both boxes but we can't tell which applies where. |
| "Biography" | Free text. Some applicants list specific contributions; others list titles and affiliations. No structure to parse. |

## Recommended Form Changes

**Replace "What project(s) do you specialize in?" with structured per-project fields:**

```
For each CNCF project you claim involvement in (up to 3):

Project 1:
  - Project name: [text]
  - Your role: [dropdown: Maintainer/Owner, Approver, Reviewer, Contributor, User/Adopter]
  - GitHub handle used in this project: [text]
  - Your most significant contribution (1 sentence): [text]
  - Are you currently active in this project? [Yes — active in last 6 months / No — previously active]

Project 2: [same fields]
Project 3: [same fields]
```

**Why 3 max:** Forces prioritization. If someone truly contributes to 6 projects, they pick the 3 where they have the most depth. This self-selects for depth over breadth. Title collectors can't list 8 projects with vague involvement.

**Why per-project role dropdown:** Separates "I'm a maintainer of Tekton" from "I'm an org member of Kubernetes." The current form makes both people check "Graduated Project Maintainer" even though their roles are different.

**Why "most significant contribution":** One sentence forces specificity. "Led the v1.30 release" is verifiable. "Contributed to the ecosystem" is not. This is the single best question for separating doers from title holders.

**Why "currently active":** Self-reported but useful. Someone who honestly says "previously active" isn't title collecting — they're being transparent about a past role. Someone who says "currently active" but has no commits in 12 months is a verification flag.

## Additional Recommended Fields

| New Field | Why |
|-----------|-----|
| "GitHub handle" (top-level, required) | Eliminates the handle-resolution step entirely. Currently we spend significant time finding handles. |
| "Have you reviewed CFP submissions before? If yes, for which event(s)?" | Direct signal for review quality dimension. More specific than "Have you served on a PC?" |
| "Link one PR review you're proud of" | Applicant self-selects their best review. Shows whether they understand what a good review looks like. Also makes review quality assessment trivial — no need to sample 5 random PRs. |
| "What makes a good Maintainer Summit talk? (2-3 sentences)" | Tests content evaluation ability directly. Generic answers ("it should be interesting and relevant") vs specific answers ("it should share lessons that apply beyond the speaker's project, with concrete takeaways maintainers can implement") are immediately distinguishable. |

## Fields to Keep As-Is

| Field | Why Keep |
|-------|---------|
| Name, Email, Company | Identity basics |
| Biography | Still useful for context, even with structured project fields |
| "Have you previously served on a Maintainer Summit Program Committee?" | Historical signal |
| Acknowledgement of time commitment | Commitment filter |
| Event Volunteer Guidelines review | Compliance |

## Fields to Remove or Restructure

| Field | Action |
|-------|--------|
| "Project Role(s)" multi-select | Replace with per-project role dropdown above. The global multi-select is the root cause of role ambiguity. |
| "What project(s) do you specialize in?" free text | Replace with structured per-project fields above. |
