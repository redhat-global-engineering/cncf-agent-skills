# License Policy (CNCF Guidelines)

## Main Project License Requirements

- **Apache 2.0**: Required/preferred for CNCF projects (100 points)
- Other licenses require TOC supermajority + Governing Board approval

## CNCF Allowlist (Automatically Approved for Dependencies)

- Apache-2.0, MIT, MIT-0, BSD-2-Clause, BSD-3-Clause, ISC
- 0BSD, OpenSSL, Python-2.0, PostgreSQL, Zlib, UPL-1.0, X11
- Score: 70 points (acceptable, but main project should use Apache 2.0)

## Not Allowed (Require Governing Board Exception)

- GPL-2.0, GPL-3.0, AGPL-3.0, LGPL variants
- Exception: eBPF programs under GPL 2.0 (blanket exception)
- Score: 0 points + auto-close

## Other Licenses

- Not on allowlist: requires Governing Board exception
- Score: 30 points + flag for review

## Exception Process

- Check https://cncf-license-exceptions.netlify.app/
- Query `license_exceptions` table for precedent
- File exception request via GitHub if needed

## Governance Scoring Breakdown (0-15 scale)

- Apache 2.0 license: 4.5 points (100 pt score -> 4.5)
- Allowlist license (MIT, BSD, ISC, etc.): 3.15 points (70 pt score -> 3.15)
- Other license (needs exception): 1.35 points (30 pt score -> 1.35)
- GPL/LGPL/AGPL: 0 points (auto-close)
- **NOTE:** Contribution agreement status does NOT affect scoring (administrative only, not a blocker)
- MAINTAINERS file exists: 1.5 points
- CODE_OF_CONDUCT.md exists: 0.75 points
- GOVERNANCE.md exists: 0.75 points
- CONTRIBUTING.md exists: 0.75 points

**Max governance score:** 10.5/15 (Apache 2.0 + all artifacts)

**Reference:** https://github.com/cncf/foundation/blob/main/policies-guidance/allowed-third-party-license-policy.md
