# toc-dd-init — reference

## Initial triage checklist (minimum)

From [operations/dd-toc-guide.md](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#initial-triageevaluation-prior-to-assignment). Mark each **met** only if the application issue body contains a link or clear assertion.

### Adoption

- [ ] Adopters file link
- [ ] Evidence of 5–7 adopters to contact (form responses or listed adopters)

### Application process principles

- [ ] GTR completed (link)
- [ ] Governance review completed (link)
- [ ] (Optional) TAG presentation link
- [ ] Vendor neutrality assertion
- [ ] CNCF expectations / moving levels acknowledgement
- [ ] Additional docs links if claimed

### Governance and maintainers

- [ ] Governance doc link
- [ ] Governance iteration notes if any
- [ ] Maintainers file link
- [ ] Active maintainer count
- [ ] Doc/code ownership
- [ ] Code of conduct (CNCF CoC)
- [ ] CoC in governance/contributing
- [ ] Subprojects listed if applicable

### Contributors and community

- [ ] Issue/change submission process
- [ ] Communication channels
- [ ] Community meetings / notes / recordings
- [ ] Contributing guide
- [ ] Active contributors + outreach efforts

### Engineering

- [ ] Goals / objectives / problem statement
- [ ] Use cases / what the project does
- [ ] Roadmap / board / milestones
- [ ] Architecture diagram/docs
- [ ] Release process

### Security

- [ ] Joint assessment if applicable
- [ ] security.md / report process
- [ ] Scorecard or hardening evidence
- [ ] Security resolution process
- [ ] Self-assessment (merged or PR)
- [ ] OpenSSF best practices badge if claimed

### Ecosystem

- [ ] Adopters file (again for ecosystem section)
- [ ] Integrations / compatibility

## Slug inference

| Signal | Slug |
| :--- | :--- |
| Title `[Incubation] HAMi Incubation Application` | `hami` |
| Repo `https://github.com/org/Repo-Name` | lowercase repo name |
| Existing `projects/<slug>/` on fork | use that slug |

## Not-ready comment template (application issue)

```markdown
Thanks for the incubation application. During initial triage we found the following items still need content or links before the TOC can assign a sponsor:

- <item>

Please complete these and re-apply (linking this issue) when ready. See the [moving levels triage guide](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#initial-triageevaluation-prior-to-assignment).
```

## Conflict / co-sponsor

If chair has soft conflict per [dd-toc-guide](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#conflicts-of-interest), note on checklist and ensure second TOC on application before upstream DD PR.

## HackMD

Optional later: sync draft per [`cncf_toc/context/toc-dd-hackmd-github-sync.md`](../../../cncf_toc/context/toc-dd-hackmd-github-sync.md). Not part of bootstrap.
