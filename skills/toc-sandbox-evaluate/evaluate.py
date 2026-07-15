#!/usr/bin/env python3
"""
CNCF Sandbox Application Evaluator

Scores sandbox applications against CNCF criteria and historical patterns.
"""

import json
import os
import re
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

# Paths
TOC_PRIVATE = Path(os.environ.get('TOC_PRIVATE', '/Users/kangell/Documents/toc-private'))
DB_PATH = TOC_PRIVATE / 'databases' / 'projects.db'
TELEMETRY_DIR = TOC_PRIVATE / 'telemetry'

# Evaluation output directory structure:
# - If SANDBOX_REVIEW_DATE env var set (YYYY-MM-DD): cncf_toc/reports/YYYY-MM-DD-sandbox-review/
# - Otherwise use quarterly: cncf_toc/reports/YYYY-QN-sandbox-review/
def get_eval_dir():
    """Get evaluation directory based on review date or current quarter"""
    review_date = os.environ.get('SANDBOX_REVIEW_DATE')  # e.g., "2026-06-24"

    if review_date:
        # Use specific date if provided
        eval_dir = TOC_PRIVATE / 'cncf_toc' / 'reports' / f'{review_date}-sandbox-review'
    else:
        # Default to quarterly structure
        now = datetime.now()
        quarter = (now.month - 1) // 3 + 1
        eval_dir = TOC_PRIVATE / 'cncf_toc' / 'reports' / f'{now.year}-Q{quarter}-sandbox-review'

    eval_dir.mkdir(parents=True, exist_ok=True)
    return eval_dir

EVAL_DIR = get_eval_dir()
TELEMETRY_DIR.mkdir(parents=True, exist_ok=True)

def gh_json(args):
    """Run gh CLI and return JSON output"""
    result = subprocess.run(
        ['gh'] + args,
        capture_output=True,
        text=True,
        env={**os.environ, 'GH_TOKEN': os.environ.get('GH_TOKEN', os.environ.get('GITHUB_TOKEN', ''))}
    )
    if result.returncode != 0:
        raise Exception(f"gh failed: {result.stderr or result.stdout}")
    return json.loads(result.stdout or '{}')

def fetch_application(issue_url):
    """Fetch sandbox application from GitHub"""
    # Parse issue number from URL
    match = re.search(r'/issues/(\d+)', issue_url)
    if not match:
        raise ValueError(f"Invalid issue URL: {issue_url}")

    issue_num = match.group(1)

    # Fetch issue data
    issue = gh_json(['issue', 'view', issue_num, '-R', 'cncf/sandbox',
                     '--json', 'number,title,url,body,createdAt'])

    return {
        'number': issue['number'],
        'title': issue['title'],
        'url': issue['url'],
        'body': issue['body'],
        'created_at': issue['createdAt'],
    }

def validate_license_content(repo_path):
    """Parse LICENSE file content and validate against CNCF policy

    Based on CNCF allowed-third-party-license-policy.md:
    - Apache 2.0: Preferred/required for main project (100 pts)
    - Allowlist (MIT, BSD, ISC, etc.): Automatically approved (70 pts)
    - GPL/LGPL/AGPL: Not on allowlist, requires exception (0 pts + auto-close)
    - Other: Requires Governing Board exception (30 pts + flag)

    Reference: https://github.com/cncf/foundation/blob/main/policies-guidance/allowed-third-party-license-policy.md
    """
    try:
        # Fetch LICENSE file from GitHub
        license_data = gh_json(['api', f'repos/{repo_path}/license'])

        if not license_data or 'license' not in license_data:
            return {'valid': False, 'type': None, 'score': 0, 'auto_close': True,
                    'reason': 'MISSING_LICENSE'}

        license_key = license_data.get('license', {}).get('key', '').lower()

        # For "other" licenses, check file content for BSL
        if license_key == 'other':
            license_content = license_data.get('content', '')
            if license_content:
                import base64
                decoded_content = base64.b64decode(license_content).decode('utf-8', errors='ignore').lower()
                if 'business source license' in decoded_content or 'bsl 1.1' in decoded_content:
                    license_key = 'bsl-1.1'

        # Apache 2.0 - Required for main project code
        if license_key == 'apache-2.0':
            return {
                'valid': True,
                'type': 'Apache-2.0',
                'score': 100,
                'message': 'Apache 2.0 license (CNCF preferred)'
            }

        # CNCF Allowlist licenses - Automatically approved for dependencies
        # Per allowed-third-party-license-policy.md
        allowlist_licenses = [
            '0bsd', 'bsd-2-clause', 'bsd-2-clause-freebsd', 'bsd-3-clause',
            'mit', 'mit-0', 'isc', 'openssl', 'psf-2.0', 'python-2.0',
            'python-2.0.1', 'postgresql', 'upl-1.0', 'x11', 'zlib'
        ]

        if license_key in allowlist_licenses:
            return {
                'valid': True,
                'type': license_key,
                'score': 70,
                'flag': 'ALLOWLIST_LICENSE',
                'message': f'{license_key.upper()} license (CNCF allowlist - may require Apache 2.0 migration for main project)'
            }

        # GPL/LGPL/AGPL/BSL - Not on allowlist, not accepted
        # BSL (Business Source License) is source-available with commercial restrictions, not open source
        # Exception: eBPF programs under GPL 2.0 have blanket exception
        prohibited_licenses = ['gpl-2.0', 'gpl-3.0', 'agpl-3.0', 'lgpl-2.1', 'lgpl-3.0', 'bsl-1.1', 'busl-1.1']
        if license_key in prohibited_licenses:
            reason_type = 'BSL_LICENSE' if 'bsl' in license_key or 'busl' in license_key else 'GPL_LICENSE'
            return {
                'valid': False,
                'type': license_key,
                'score': 0,
                'auto_close': True,
                'reason': reason_type,
                'message': f'{license_key.upper()} license not on CNCF allowlist. Project must use Apache 2.0 or allowlist license BEFORE acceptance. Promises to "convert later" are not acceptable.'
            }

        # Other licenses - Require Governing Board exception
        else:
            return {
                'valid': False,
                'type': license_key,
                'score': 30,
                'flag': 'REQUIRES_EXCEPTION',
                'message': f'{license_key} license not on CNCF allowlist. Requires Governing Board review and exception approval.'
            }

    except Exception as e:
        print(f"warning: could not validate license: {e}", file=sys.stderr)
        return {'valid': False, 'type': None, 'score': 0, 'flag': 'LICENSE_CHECK_FAILED'}

def check_contribution_agreement(issue_number):
    """Check contribution agreement status via GitHub labels

    IMPORTANT: CA signing is ADMINISTRATIVE ONLY - does NOT block evaluation or TOC vote.
    Projects can be accepted with unsigned CA; signing completes before onboarding.
    """
    try:
        issue_data = gh_json(['api', f'repos/cncf/sandbox/issues/{issue_number}'])
        labels = [label['name'] for label in issue_data.get('labels', [])]

        if 'contribution-agreement/signed' in labels:
            return {'signed': True, 'note': 'CA signed'}

        elif 'contribution-agreement/unsigned' in labels:
            return {
                'signed': False,
                'note': 'CA unsigned - administrative only, does NOT block evaluation or vote'
            }

        else:
            # Check age - if > 14 days without label, flag it
            created_at = datetime.fromisoformat(issue_data['created_at'].replace('Z', '+00:00'))
            age_days = (datetime.now(timezone.utc) - created_at).days

            if age_days > 14:
                return {
                    'signed': None,
                    'flag': 'CA_STATUS_UNKNOWN',
                    'note': f'CA status unclear after {age_days} days - does NOT block evaluation'
                }
            else:
                return {'signed': None, 'flag': 'CA_PENDING', 'note': 'CA pending - does NOT block evaluation'}

    except Exception as e:
        print(f"warning: could not check contribution agreement: {e}", file=sys.stderr)
        return {'signed': None, 'flag': 'CA_CHECK_FAILED', 'note': 'CA check failed - does NOT block evaluation'}

def assess_community_momentum(repo_path, maintainers_file_info=None):
    """Multi-factor community health assessment (Phase 1 Critical)

    CNCF Sandbox Requirement: 3+ maintainers from 2+ organizations

    Args:
        repo_path: Main project repo path (owner/repo)
        maintainers_file_info: Optional dict with 'repo' and 'path' keys pointing to
                              MAINTAINERS file (e.g., from application link)
    """
    score = 0
    flags = []
    details = {}
    critical_failures = []

    try:
        # 0. CRITICAL: Check maintainer count (CNCF requirement)
        # Use MAINTAINERS file from application link if provided, otherwise check main repo
        maintainer_count = 0
        maintainer_orgs = set()
        maintainer_usernames = []

        # Determine which MAINTAINERS file to fetch
        if maintainers_file_info:
            # Use application-provided MAINTAINERS file location
            fetch_repo = maintainers_file_info['repo']
            fetch_path = maintainers_file_info['path']
            details['maintainers_file'] = f"{fetch_repo}/{fetch_path}"
        else:
            # Default to main project repo
            fetch_repo = repo_path
            fetch_path = 'MAINTAINERS.md'
            details['maintainers_file'] = None

        try:
            # Fetch the MAINTAINERS file
            if maintainers_file_info or fetch_path == 'MAINTAINERS.md':
                maintainers_content = gh_json(['api', f'repos/{fetch_repo}/contents/{fetch_path}'])
                if maintainers_content and 'content' in maintainers_content:
                    import base64
                    import re
                    content = base64.b64decode(maintainers_content['content']).decode('utf-8')

                    # Parse GitHub usernames AND companies from markdown table
                    # Common formats:
                    # - | Name | @username | Company |
                    # - | Name | username | Company |  (no @ symbol)
                    # - | Name | [username](link) | Company |
                    maintainer_companies = []  # Track companies from MAINTAINERS file
                    lines = content.split('\n')

                    # First pass: detect which columns have usernames and companies
                    header_line = None
                    username_col_idx = None
                    company_col_idx = None
                    for line in lines:
                        if '|' in line:
                            lower_line = line.lower()
                            if ('github' in lower_line or 'maintainer' in lower_line) and ('id' in lower_line or 'name' in lower_line):
                                # This is the header row
                                cols = [c.strip().lower() for c in line.split('|')]
                                for idx, col in enumerate(cols):
                                    if 'github' in col and ('id' in col or 'user' in col):
                                        username_col_idx = idx
                                    elif 'company' in col or 'affiliation' in col or 'organization' in col:
                                        company_col_idx = idx
                                break

                    # Second pass: extract usernames and companies
                    for line in lines:
                        if '|' in line and not line.startswith('|---') and not line.startswith('|===='):
                            # Skip separator rows (contain only |, -, and whitespace)
                            if re.match(r'^[\|\s\-:]+$', line):
                                continue
                            # Skip header and example rows
                            lower_line = line.lower()
                            if ('github' in lower_line or 'maintainer' in lower_line) and ('name' in lower_line or 'id' in lower_line):
                                continue
                            if 'example' in lower_line or 'your organization' in lower_line:
                                continue

                            cols = [c.strip() for c in line.split('|')]

                            # Extract username from identified column
                            if username_col_idx is not None and username_col_idx < len(cols):
                                username = cols[username_col_idx].lstrip('@').strip()
                                if username and re.match(r'^[a-zA-Z0-9_-]+$', username):
                                    maintainer_usernames.append(username)

                                    # Extract company if column identified
                                    if company_col_idx is not None and company_col_idx < len(cols):
                                        company = cols[company_col_idx].strip()
                                        if company and company not in ['', 'N/A', 'n/a', 'NA']:
                                            maintainer_companies.append(company.lower())
                            else:
                                # Fallback: try to extract username from any column
                                username_matches = re.findall(r'@([a-zA-Z0-9_-]+)', line)
                                if not username_matches:
                                    for col in cols:
                                        if re.match(r'^[a-zA-Z0-9_-]+$', col) and len(col) > 1:
                                            if col not in ['Name', 'GitHub', 'ID', 'Company', 'Affiliation', 'Organization', '', '----']:
                                                username_matches.append(col)
                                                break
                                if username_matches:
                                    maintainer_usernames.extend(username_matches)

                    maintainer_count = len(maintainer_usernames)

                    # If MAINTAINERS file has explicit company column, use that for org diversity
                    if maintainer_companies:
                        orgs_from_file = set(maintainer_companies)
                        details['orgs_from_maintainers_file'] = list(orgs_from_file)
                        details['org_count_from_file'] = len(orgs_from_file)
                        # Use file-based org count as authoritative
                        maintainer_orgs = orgs_from_file
                    if maintainers_file_info:
                        details['maintainers_file'] = fetch_path
        except:
            # Try MAINTAINERS (no .md extension) in main repo if default path failed
            if not maintainers_file_info:
                try:
                    maintainers_content = gh_json(['api', f'repos/{repo_path}/contents/MAINTAINERS'])
                    if maintainers_content and 'content' in maintainers_content:
                        import base64
                        content = base64.b64decode(maintainers_content['content']).decode('utf-8')
                        # Simple count: lines with @ symbol (GitHub handles)
                        import re
                        maintainer_usernames = re.findall(r'@([a-zA-Z0-9_-]+)', content)
                        maintainer_count = len(maintainer_usernames)
                        details['maintainers_file'] = 'MAINTAINERS'
                except:
                    pass

        details['maintainers_declared'] = maintainer_count

        # Fetch organization info for declared maintainers (if not already from MAINTAINERS file company column)
        if maintainer_count > 0 and maintainer_usernames and not maintainer_orgs:
            orgs_found = set()
            for username in maintainer_usernames:
                try:
                    # 1. Check user profile company field
                    user_data = gh_json(['api', f'users/{username}'])
                    if user_data:
                        company = user_data.get('company', '').strip()
                        if company:
                            # Normalize: remove @ prefix, lowercase, clean whitespace
                            org = company.lstrip('@').strip().lower()
                            if org and org not in ['none', 'n/a', 'independent', 'freelance', 'self', '']:
                                orgs_found.add(org)

                        # 2. Check GitHub organizations user belongs to (ONLY if no company field)
                        # NOTE: GitHub org memberships are misleading - people join many OSS orgs
                        # Priority: company field > MAINTAINERS file > GitHub orgs
                        if not company:
                            try:
                                user_orgs = gh_json(['api', f'users/{username}/orgs'])
                                if user_orgs:
                                    for org_data in user_orgs[:3]:  # Check first 3 orgs
                                        org_login = org_data.get('login', '').lower()
                                        if org_login:
                                            orgs_found.add(org_login)
                            except:
                                pass
                except Exception as e:
                    print(f"warning: could not check orgs for {username}: {e}", file=sys.stderr)

            maintainer_orgs = orgs_found
            details['maintainer_orgs_count'] = len(orgs_found)
            details['orgs_detected'] = list(orgs_found)[:10]  # Store first 10 for reporting

        # 1. Contributor diversity (30 points max)
        contributors = gh_json(['api', f'repos/{repo_path}/contributors', '-q', '.[0:100]'])
        # Filter out bots
        human_contributors = [c for c in (contributors or []) if not c.get('login', '').endswith('[bot]')]
        contributor_count = len(human_contributors)

        # FALLBACK: If no MAINTAINERS file, use top contributors as proxy
        # CNCF requires 3+ maintainers from 2+ orgs - check organization diversity
        if maintainer_count == 0 and contributor_count > 0:
            # Estimate maintainer count from top contributors (>10% of commits or top 5)
            total_commits = sum(c.get('contributions', 0) for c in human_contributors)
            if total_commits > 0:
                # Top contributors (>10% of commits) are likely maintainers
                estimated_maintainers = [c for c in human_contributors if c.get('contributions', 0) / total_commits > 0.10]
                # Cap at top 5 contributors
                estimated_maintainers = estimated_maintainers[:5] if len(estimated_maintainers) > 5 else estimated_maintainers
                # But at least count top 3 if they exist
                if len(estimated_maintainers) < 3 and len(human_contributors) >= 3:
                    estimated_maintainers = human_contributors[:3]

                maintainer_count = len(estimated_maintainers)
                details['maintainers_estimated'] = maintainer_count
                details['maintainers_source'] = 'estimated from top contributors'

                # Check organization diversity for estimated maintainers
                # Use multiple signals: GitHub orgs, company field, email domains
                orgs_found = set()
                for contributor in estimated_maintainers:
                    login = contributor.get("login")
                    try:
                        # 1. Check user profile company field
                        user_data = gh_json(['api', f'users/{login}'])
                        company = user_data.get('company', '').strip()
                        if company:
                            # Normalize: remove @ prefix, lowercase, clean whitespace
                            org = company.lstrip('@').strip().lower()
                            if org and org not in ['none', 'n/a', 'independent', 'freelance', 'self']:
                                orgs_found.add(org)

                        # 2. Check GitHub organizations user belongs to
                        try:
                            user_orgs = gh_json(['api', f'users/{login}/orgs'])
                            if user_orgs:
                                for org_data in user_orgs[:3]:  # Check first 3 orgs
                                    org_login = org_data.get('login', '').lower()
                                    if org_login:
                                        orgs_found.add(org_login)
                        except:
                            pass

                        # 3. Infer from email domain (if available from commits)
                        # Note: GitHub API doesn't expose email by default, would need commit search
                        # Skip for now to avoid rate limits

                    except Exception as e:
                        print(f"warning: could not check orgs for {login}: {e}", file=sys.stderr)

                maintainer_orgs = orgs_found
                details['maintainer_orgs_estimated'] = len(orgs_found)
                details['orgs_detected'] = list(orgs_found)[:5]  # Store first 5 for reporting
            else:
                maintainer_count = min(contributor_count, 3)
                details['maintainers_estimated'] = maintainer_count
                details['maintainers_source'] = 'fallback to contributor count'

        # CRITICAL FAILURE: Less than 3 maintainers (declared or estimated)
        if maintainer_count < 3:
            critical_failures.append(f'INSUFFICIENT_MAINTAINERS: {maintainer_count} maintainer(s) (minimum 3 required) - {"no MAINTAINERS file, estimated from contributors" if details.get("maintainers_estimated") else "from MAINTAINERS file"}')
            flags.append('CRITICAL_INSUFFICIENT_MAINTAINERS')

        # CRITICAL FAILURE: Less than 2 organizations
        org_count = len(maintainer_orgs) if maintainer_orgs else details.get('maintainer_orgs_estimated', 0)
        if org_count < 2:
            critical_failures.append(f'INSUFFICIENT_ORG_DIVERSITY: {org_count} organization(s) represented (minimum 2 required)')
            flags.append('CRITICAL_SINGLE_ORG')

        # Estimate unique orgs from email domains (simplified)
        unique_orgs = len(set(c.get('login', '')[:3] for c in human_contributors[:20]))

        if contributor_count >= 10 and unique_orgs >= 3:
            score += 30
        elif contributor_count >= 5 and unique_orgs >= 2:
            score += 20
        elif contributor_count >= 3:
            score += 10
        else:
            flags.append('SINGLE_CONTRIBUTOR_RISK')
            if contributor_count <= 1:
                critical_failures.append(f'SINGLE_CONTRIBUTOR: Only {contributor_count} human contributor(s)')

        details['contributors'] = contributor_count
        details['estimated_orgs'] = unique_orgs

        # 2. Commit activity (25 points max)
        # Get recent commits
        commits_data = gh_json(['api', f'repos/{repo_path}/commits', '-q', '.[0:100]'])

        if commits_data:
            recent_commits = [c for c in commits_data if c.get('commit', {}).get('author', {}).get('date')]

            # Count commits in last 30 and 90 days
            now = datetime.now(timezone.utc)
            commits_30d = sum(1 for c in recent_commits
                            if (now - datetime.fromisoformat(c['commit']['author']['date'].replace('Z', '+00:00'))).days <= 30)
            commits_90d = sum(1 for c in recent_commits
                            if (now - datetime.fromisoformat(c['commit']['author']['date'].replace('Z', '+00:00'))).days <= 90)

            if commits_30d >= 10 and commits_90d >= 30:
                score += 25
            elif commits_30d >= 3 and commits_90d >= 10:
                score += 15
            elif commits_90d < 5:
                flags.append('LOW_ACTIVITY')
            else:
                score += 5

            details['commits_30d'] = commits_30d
            details['commits_90d'] = commits_90d

        # 3. Issue/PR engagement (20 points max)
        repo_data = gh_json(['api', f'repos/{repo_path}'])

        if repo_data:
            open_issues = repo_data.get('open_issues_count', 0)

            # Estimate activity level
            if open_issues > 5:
                score += 20
            elif open_issues > 2:
                score += 10
            else:
                flags.append('LOW_ENGAGEMENT')

            details['open_issues'] = open_issues

        # 4. Stars/forks (15 points max - secondary signal)
        if repo_data:
            stars = repo_data.get('stargazers_count', 0)
            forks = repo_data.get('forks_count', 0)

            if stars > 500 or forks > 50:
                score += 15
            elif stars > 100 or forks > 10:
                score += 10
            elif stars > 20 or forks > 3:
                score += 5

            details['stars'] = stars
            details['forks'] = forks

        # 5. Adopters (10 points max)
        try:
            adopters_file = gh_json(['api', f'repos/{repo_path}/contents/ADOPTERS.md'])
            if adopters_file:
                score += 10
            else:
                flags.append('NO_ADOPTERS_LIST')
        except:
            flags.append('NO_ADOPTERS_LIST')

    except Exception as e:
        print(f"warning: could not assess community momentum: {e}", file=sys.stderr)
        flags.append('MOMENTUM_CHECK_FAILED')

    # Determine auto-close based on threshold
    auto_close = False
    reason = None

    # CRITICAL: Auto-close if critical failures exist
    if critical_failures:
        auto_close = True
        reason = '; '.join(critical_failures)
        message = f'Critical failure(s): {reason}'
    elif score < 30:
        auto_close = True
        reason = 'INSUFFICIENT_MOMENTUM'
        message = 'Project lacks community momentum. Build community and re-apply in 6-12 months.'
    elif score < 60:
        message = 'Moderate community momentum. TOC discussion recommended.'
    else:
        message = 'Strong community momentum.'

    return {
        'score': score,
        'auto_close': auto_close,
        'reason': reason,
        'message': message if reason else None,
        'flags': flags,
        'details': details,
        'critical_failures': critical_failures
    }

def parse_application(body):
    """Parse application body for key fields

    Supports both old and new sandbox application templates:
    - Old: # Project Name format
    - New: ### Project summary format (GitHub issue form template)
    """
    data = {
        'project_name': None,
        'description': None,
        'repo_url': None,
        'sponsor': None,
        'license': None,
    }

    # Extract project name from "### Project summary" section (new template)
    summary_match = re.search(r'###\s+Project summary\s*\n\s*\n(.+?)(?:\n\n###|\Z)', body, re.DOTALL)
    if summary_match:
        summary = summary_match.group(1).strip()
        # Project name is usually first few words before "is a/an"
        name_from_summary = re.match(r'^([^.]+?)\s+is\s+(?:a|an)\s+', summary)
        if name_from_summary:
            data['project_name'] = name_from_summary.group(1).strip()
        else:
            # Fallback: use first sentence
            data['project_name'] = summary.split('.')[0].strip()

    # Fallback: Extract project name from first # heading (old template)
    if not data['project_name']:
        name_match = re.search(r'^#\s+(.+)', body, re.MULTILINE)
        if name_match:
            data['project_name'] = name_match.group(1).strip()

    # Extract description from "### Project description" section (new template)
    desc_match = re.search(r'###\s+Project description\s*\n\s*\n(.+?)(?:\n\n###|\Z)', body, re.DOTALL)
    if desc_match:
        data['description'] = desc_match.group(1).strip()

    # Extract repository URL from "### Project repo URL" section (new template)
    repo_section_match = re.search(r'###\s+Project repo URL.*?\n\s*\n(.+?)(?:\n|$)', body, re.DOTALL)
    if repo_section_match:
        repo_url = repo_section_match.group(1).strip()
        if repo_url.startswith('http'):
            data['repo_url'] = repo_url

    # Fallback: Extract any GitHub URL from body
    if not data['repo_url']:
        repo_match = re.search(r'https://github\.com/[\w-]+/[\w.-]+', body)
        if repo_match:
            data['repo_url'] = repo_match.group(0)

    # Check for sponsor
    if re.search(r'sponsor', body, re.IGNORECASE):
        data['sponsor'] = True

    # Extract license from "### License" section (new template)
    license_section_match = re.search(r'###\s+License.*?\n\s*\n(.+?)(?:\n|$)', body, re.DOTALL)
    if license_section_match:
        data['license'] = license_section_match.group(1).strip()
    else:
        # Fallback: search anywhere in body
        license_match = re.search(r'license[:\s]+(\S+)', body, re.IGNORECASE)
        if license_match:
            data['license'] = license_match.group(1)

    return data

def check_trademark_violations(parsed):
    """Check for CNCF trademark policy violations in project naming

    Based on Linux Foundation Trademark Usage Guidelines and CNCF policies.

    Prohibited patterns:
    - Using "kube-" prefix without permission (Kubernetes trademark)
    - Using "CNCF" in project name
    - Using other CNCF project names as prefixes without permission
    - Confusingly similar to existing CNCF trademarks

    Reference:
    - https://www.linuxfoundation.org/trademark-usage
    - https://www.cncf.io/brand-guidelines/
    - Analysis of 200 applications: 1 rejected for "kube-" prefix violation
    """
    try:
        project_name = (parsed.get('project_name') or '').lower()

        # CNCF-specific prohibited patterns
        if 'cncf' in project_name:
            return {
                'violation': True,
                'reason': 'Project name contains "CNCF"',
                'message': 'Project names cannot include "CNCF" per CNCF Brand Guidelines. Reference: https://www.cncf.io/brand-guidelines/'
            }

        # Kubernetes trademark - "kube-" prefix requires permission
        if project_name.startswith('kube-') or project_name.startswith('k8s-'):
            return {
                'violation': True,
                'reason': 'Unauthorized use of Kubernetes trademark (kube-/k8s- prefix)',
                'message': 'Using "kube-" or "k8s-" prefix requires explicit permission from Kubernetes trademark holders. Please rename or obtain permission. Reference: https://www.linuxfoundation.org/trademark-usage'
            }

        # Other major CNCF project prefixes that typically require permission
        protected_prefixes = [
            'prometheus-', 'envoy-', 'containerd-', 'etcd-', 'coredns-',
            'fluentd-', 'jaeger-', 'vitess-', 'helm-', 'harbor-',
            'rook-', 'cilium-', 'argo-', 'flux-', 'linkerd-'
        ]

        for prefix in protected_prefixes:
            if project_name.startswith(prefix):
                project_base = prefix.rstrip('-')
                return {
                    'violation': True,
                    'reason': f'Unauthorized use of {project_base.capitalize()} trademark as prefix',
                    'message': f'Using "{prefix}" prefix may violate {project_base.capitalize()} trademark. Consider renaming or clarify relationship with upstream project. Reference: https://www.linuxfoundation.org/trademark-usage'
                }

        # "Cloud Native" in project name (potentially confusing with CNCF brand)
        if 'cloudnative' in project_name.replace(' ', '').replace('-', ''):
            return {
                'violation': False,  # Not auto-close, but flag for review
                'flag': 'TRADEMARK_REVIEW_NEEDED',
                'reason': 'Project name includes "Cloud Native"',
                'message': 'Using "Cloud Native" in project name may be confusing with CNCF brand. Please clarify relationship or consider alternative naming.'
            }

        return {'violation': False}

    except Exception as e:
        print(f"warning: could not check trademark violations: {e}", file=sys.stderr)
        return {'violation': False}


def detect_reference_architecture_pattern(parsed):
    """Detect if submission is a reference architecture rather than reusable project

    Reference architectures are organization-specific implementations that demonstrate
    cloud native patterns but are not intended as reusable open source projects.

    These should be submitted to https://architecture.cncf.io/ instead of Sandbox.

    Detection criteria:
    - Organization-specific naming (e.g., "Acme Corp Platform", "ZEISS Order Fulfillment")
    - Implementation details rather than generic capabilities
    - Proprietary business logic or workflows
    - Company-specific deployment patterns
    - Internal tooling not designed for external adoption
    """
    try:
        project_name = (parsed.get('project_name') or '').lower()
        description = (parsed.get('description') or '').lower()

        # Organization-specific indicators
        org_indicators = [
            'internal platform', 'internal tool', 'company platform',
            'our platform', 'our implementation', 'our deployment',
            'corporate', 'enterprise platform for', 'proprietary',
            'custom platform', 'bespoke', 'in-house'
        ]

        # Business process indicators (vs generic capabilities)
        business_process_indicators = [
            'order fulfillment', 'supply chain', 'billing system',
            'customer portal', 'sales platform', 'crm',
            'inventory management', 'manufacturing', 'procurement'
        ]

        # Organization name patterns (common company suffixes)
        # This would catch "Acme Corp Platform", "ZEISS Vision Care", etc.
        org_name_patterns = [
            r'\b(corp|corporation|inc|incorporated|ltd|limited|gmbh|ag|sa|llc|llp)\b',
            r'\b(solutions|systems|technologies|services|group|international)\b platform',
        ]

        # Check indicators in project name or description
        combined_text = f"{project_name} {description}"

        # Org-specific language
        for indicator in org_indicators:
            if indicator in combined_text:
                return {
                    'is_reference_arch': True,
                    'reason': f'Organization-specific implementation: "{indicator}" detected',
                    'message': 'This appears to be an organization-specific platform implementation rather than a reusable open source project. Please submit to CNCF TAB Reference Architectures (https://architecture.cncf.io/) instead of Sandbox.'
                }

        # Business process language
        for indicator in business_process_indicators:
            if indicator in combined_text:
                return {
                    'is_reference_arch': True,
                    'reason': f'Business process implementation: "{indicator}" detected',
                    'message': 'This appears to be a business process implementation rather than a generic cloud native tool. Please submit to CNCF TAB Reference Architectures (https://architecture.cncf.io/) instead of Sandbox.'
                }

        # Organization name patterns
        for pattern in org_name_patterns:
            if re.search(pattern, combined_text):
                return {
                    'is_reference_arch': True,
                    'reason': f'Organization-specific naming pattern detected',
                    'message': 'This appears to be an organization-specific platform (company name in project title). Please submit to CNCF TAB Reference Architectures (https://architecture.cncf.io/) instead of Sandbox.'
                }

        return {'is_reference_arch': False}

    except Exception as e:
        print(f"warning: could not detect reference architecture pattern: {e}", file=sys.stderr)
        return {'is_reference_arch': False}


def validate_required_fields(body, repo_path=None):
    """Validate required fields from sandbox application template

    Based on https://github.com/cncf/sandbox/blob/main/.github/ISSUE_TEMPLATE/application.yml

    Required fields that can be checked:
    - Project summary (checked via project_name)
    - Project description
    - Project repo URL
    - Website URL
    - Roadmap (section in issue)
    - Contributing guide (file in repo)
    - Code of Conduct (file in repo)
    - Maintainers file (file in repo)
    - Security policy file (file in repo)
    - Why CNCF? (section in issue)
    - Cloud native fit (section in issue)
    - Application contact email(s) (section in issue)
    """
    missing = []

    # Check issue body sections
    required_sections = [
        ('### Why CNCF?', 'Why CNCF section'),
        ('### Cloud native \'fit\'', 'Cloud native fit section'),
        ('### Roadmap', 'Roadmap section'),
        ('### Website URL', 'Website URL'),
        ('### Application contact email', 'Application contact email'),
    ]

    for section_header, field_name in required_sections:
        if section_header not in body:
            missing.append(f"Missing required field: {field_name}")

    # Check required files in repo (if repo_path provided)
    if repo_path:
        required_files = {
            'CONTRIBUTING.md': 'Contributing guide',
            'CODE_OF_CONDUCT.md': 'Code of Conduct',
            'SECURITY.md': 'Security policy',
        }

        try:
            repo_contents = gh_json(['api', f'repos/{repo_path}/contents'])
            if repo_contents:
                repo_files = [f.get('name', '').upper() for f in repo_contents if f.get('type') == 'file']

                for file_name, display_name in required_files.items():
                    if file_name.upper() not in repo_files:
                        # Check .github/ directory
                        try:
                            github_contents = gh_json(['api', f'repos/{repo_path}/contents/.github'])
                            github_files = [f.get('name', '').upper() for f in github_contents if f.get('type') == 'file']
                            if file_name.upper() not in github_files:
                                missing.append(f"Missing required file: {display_name} ({file_name})")
                        except:
                            missing.append(f"Missing required file: {display_name} ({file_name})")
        except Exception as e:
            print(f"warning: could not check required files: {e}", file=sys.stderr)

    return missing

def check_auto_close(app_data, parsed, issue_number):
    """Check if application meets auto-close criteria (v2.3 enhanced with required fields)"""
    reasons = []

    # Phase 1 Critical Checks

    # 0. Trademark Violations (NEW v2.2)
    trademark_check = check_trademark_violations(parsed)
    if trademark_check.get('violation'):
        reasons.append(trademark_check.get('message', trademark_check.get('reason')))

    # 1. Reference Architecture Pattern Check
    ref_arch_check = detect_reference_architecture_pattern(parsed)
    if ref_arch_check.get('is_reference_arch'):
        reasons.append(ref_arch_check.get('message', ref_arch_check.get('reason')))

    # 1.5. CNCF Subproject Separation Check (NEW v2.4)
    # If repo is under existing CNCF project org, requires evidence of formal vote/decision
    if parsed.get('repo_url'):
        try:
            import re  # Ensure re is available in this scope
            repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')
            repo_org = repo_path.split('/')[0]

            # Check if this org belongs to an existing CNCF project
            # Known CNCF project organizations (manual list + DB check)
            known_cncf_orgs = {
                'kubernetes', 'prometheus', 'envoyproxy', 'containerd', 'coredns',
                'etcd-io', 'fluxcd', 'goharbor', 'helm', 'linkerd', 'rook',
                'thanos-io', 'tikv', 'vitessio', 'jaegertracing', 'open-telemetry',
                'grpc', 'cni-genie', 'crossplane', 'dapr', 'dragonfly-io',
                'falcosecurity', 'fluent', 'keptn', 'longhorn', 'open-policy-agent',
                'spiffe', 'emissary-ingress', 'kubevirt', 'cncf', 'buildpacks',
                'cloudevents', 'cnabio', 'openkruise', 'metal3-io', 'kuma',
                'litmus-chaos', 'openebs', 'kubeedge', 'strimzi', 'cubeio',
                'kaito-project',  # Kaito is CNCF Sandbox
            }

            existing_project = None
            if repo_org.lower() in known_cncf_orgs:
                # Determine project name from org
                existing_project = (repo_org, 'sandbox/incubation/graduated')  # Simplified
            else:
                # Also check database
                conn_check = sqlite3.connect(DB_PATH) if DB_PATH.exists() else None
                if conn_check:
                    cursor = conn_check.cursor()
                    cursor.execute("""
                        SELECT name, current_level FROM projects
                        WHERE github_org = ? OR primary_repo LIKE ? OR slug = ?
                    """, (repo_org, f'%{repo_org}%', repo_org.lower()))

                    existing_project = cursor.fetchone()
                    conn_check.close()

            if existing_project:
                project_name = existing_project[0] if existing_project[0] else repo_org
                level = existing_project[1] if len(existing_project) > 1 else 'CNCF'

                # TOC HARD REQUIREMENT: Public vote issue in parent project repository
                # Must be a GitHub issue link to the parent project's repo, not just a mention
                body = app_data.get('body', '')

                # Look for GitHub issue links to the parent project
                # Pattern: https://github.com/{parent_org}/{repo}/issues/{number}
                import re
                parent_vote_issue_pattern = rf'https://github\.com/{re.escape(repo_org)}/[^/]+/issues/\d+'
                vote_issue_links = re.findall(parent_vote_issue_pattern, body)

                # Also check for explicit vote keywords near the links
                has_public_vote_issue = False
                if vote_issue_links:
                    # Verify at least one link is mentioned in context of a vote/decision
                    for link in vote_issue_links:
                        # Get surrounding text (±200 chars) around the link
                        link_pos = body.find(link)
                        if link_pos >= 0:
                            context_start = max(0, link_pos - 200)
                            context_end = min(len(body), link_pos + len(link) + 200)
                            context = body[context_start:context_end].lower()

                            # Check if this link is mentioned as a vote/decision
                            vote_keywords = ['vote', 'voted', 'decision', 'approved', 'consensus',
                                           'maintainer', 'community', 'tsc', 'separation', 'split']
                            if any(keyword in context for keyword in vote_keywords):
                                has_public_vote_issue = True
                                break

                if not has_public_vote_issue:
                    reasons.append(f"SUBPROJECT_SEPARATION_MISSING_PUBLIC_VOTE: Repository is under {project_name} ({level}) organization. TOC HARD REQUIREMENT: Application must include link to public GitHub issue in {project_name} repository documenting maintainer vote approving subproject separation. This is a mandatory requirement for any subproject moving out of an existing CNCF project.")
        except Exception as e:
            print(f"warning: could not check CNCF subproject separation: {e}", file=sys.stderr)

    # 2. License validation (auto-reject GPL)
    if parsed.get('repo_url'):
        try:
            repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')
            license_check = validate_license_content(repo_path)

            if license_check.get('auto_close'):
                reasons.append(license_check.get('message', license_check.get('reason')))

        except Exception as e:
            print(f"warning: could not check license: {e}", file=sys.stderr)

    # 3. Community momentum check (with MAINTAINERS from application link)
    if parsed.get('repo_url'):
        try:
            repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')

            # Extract MAINTAINERS file location from application if provided
            maintainers_file_info = None
            if app_data.get('body'):
                import re
                body = app_data.get('body', '')
                maintainers_section = re.search(r'###\s+Maintainers file\s*\n\s*\n(.+?)(?:\n\n###|\Z)', body, re.DOTALL)
                if maintainers_section:
                    maintainers_link = maintainers_section.group(1).strip()
                    if maintainers_link.startswith('http') and 'github.com' in maintainers_link and '/blob/' in maintainers_link:
                        github_match = re.search(r'github\.com/([^/]+/[^/]+)/blob/([^/]+)/(.+)', maintainers_link)
                        if github_match:
                            maintainers_file_info = {
                                'repo': github_match.group(1),
                                'path': github_match.group(3)
                            }

            momentum_check = assess_community_momentum(repo_path, maintainers_file_info=maintainers_file_info)

            if momentum_check.get('auto_close'):
                reasons.append(momentum_check.get('message', momentum_check.get('reason')))

        except Exception as e:
            print(f"warning: could not assess momentum: {e}", file=sys.stderr)

    # 3.5. MAINTAINERS file validation (CRITICAL - v2.3)
    # Without MAINTAINERS.md or .project file, TOC cannot verify 3+ maintainers from 2+ organizations
    # Template requires "maintainers file or .project repo" (required: true)
    if app_data.get('body'):
        try:
            # Extract MAINTAINERS file link from application
            body = app_data.get('body', '')

            # Find the Maintainers file section
            maintainers_section = re.search(r'###\s+Maintainers file\s*\n\s*\n(.+?)(?:\n\n###|\Z)', body, re.DOTALL)

            if maintainers_section:
                maintainers_link = maintainers_section.group(1).strip()

                # Check for invalid entries
                if 'graphs/contributors' in maintainers_link:
                    reasons.append("MISSING_MAINTAINERS_FILE: Application links to contributors graph instead of MAINTAINERS.md or .project file (required: template field is mandatory - TOC cannot verify 3+ maintainers from 2+ organizations without proper file)")
                elif 'N/A' in maintainers_link or 'will be added' in maintainers_link:
                    reasons.append("MISSING_MAINTAINERS_FILE: Application states MAINTAINERS file 'will be added' or is 'N/A' (required: template field is mandatory - file must exist before TOC review)")
                elif maintainers_link.startswith('http') and 'github.com' not in maintainers_link:
                    # Links to external website instead of GitHub file
                    reasons.append("MISSING_MAINTAINERS_FILE: Application links to external website instead of GitHub MAINTAINERS.md file (required: must be in GitHub repository for TOC verification)")
                elif maintainers_link.startswith('http') and 'github.com' in maintainers_link:
                    # Validate it's actually a file link, not just a repo link
                    if '/blob/' in maintainers_link or '/tree/' in maintainers_link:
                        # Looks like a valid GitHub file link
                        # Extract repo path and file path
                        github_match = re.search(r'github\.com/([^/]+/[^/]+)/blob/([^/]+)/(.+)', maintainers_link)
                        if github_match:
                            file_repo = github_match.group(1)
                            file_path = github_match.group(3)

                            # Verify the file actually exists
                            try:
                                gh_json(['api', f'repos/{file_repo}/contents/{file_path}'])
                                # File exists - good!
                            except:
                                reasons.append(f"MISSING_MAINTAINERS_FILE: Application links to {maintainers_link} but file does not exist (404)")
                    else:
                        reasons.append("MISSING_MAINTAINERS_FILE: Application provides GitHub link but not to a MAINTAINERS.md file (must link to /blob/ path)")
                else:
                    # No valid link provided
                    reasons.append("MISSING_MAINTAINERS_FILE: No valid MAINTAINERS file link provided in application")
            else:
                reasons.append("MISSING_MAINTAINERS_FILE: Maintainers file section not found in application")
        except Exception as e:
            print(f"warning: could not check MAINTAINERS file: {e}", file=sys.stderr)

    # 4. Required fields validation (NEW v2.3)
    repo_path = None
    if parsed.get('repo_url'):
        repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')

    missing_fields = validate_required_fields(app_data.get('body', ''), repo_path)
    if missing_fields:
        # Don't auto-close for missing fields, but log them as warnings
        # TOC may want to request completion rather than immediate rejection
        for field in missing_fields[:5]:  # Limit to first 5 to avoid overwhelming
            print(f"warning: {field}", file=sys.stderr)

    # Basic required fields (auto-close if critical ones missing)
    if not parsed.get('project_name'):
        reasons.append("Missing project_name")
    if not parsed.get('repo_url'):
        reasons.append("Missing repository URL")

    # Check repository age (if repo URL available)
    if parsed.get('repo_url'):
        try:
            repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')
            repo_data = gh_json(['api', f'repos/{repo_path}'])

            # Check repo age
            created_at = datetime.fromisoformat(repo_data['created_at'].replace('Z', '+00:00'))
            age_months = (datetime.now(timezone.utc) - created_at).days / 30
            if age_months < 6:
                reasons.append(f"Repository age: {age_months:.1f} months (< 6 month minimum)")

        except Exception as e:
            print(f"warning: could not check repo metadata: {e}", file=sys.stderr)

    return len(reasons) > 0, reasons

def query_similar_projects(category, conn):
    """Find similar projects from database"""
    cursor = conn.cursor()
    cursor.execute("""
        SELECT slug, name, current_level, time_to_graduation_days
        FROM projects
        WHERE landscape_category = ? AND has_graduated = 1
        ORDER BY graduation_date DESC
        LIMIT 5
    """, (category,))

    return [{'slug': r[0], 'name': r[1], 'level': r[2], 'grad_days': r[3]}
            for r in cursor.fetchall()]

def check_governance_artifacts(repo_path):
    """Check for required governance files based on CNCF governance template"""
    try:
        # Required for sandbox (from governance-review-template.md)
        required_docs = {
            'GOVERNANCE.md': 0,
            'MAINTAINERS': 0,
            'MAINTAINERS.md': 0,
            'CODE_OF_CONDUCT.md': 0,
            'CONTRIBUTING.md': 0,
        }

        # Check which files exist
        repo_data = gh_json(['api', f'repos/{repo_path}/contents'])
        repo_files = [f['name'].upper() for f in repo_data if f['type'] == 'file']

        # GOVERNANCE.md (suggested for incubating)
        if 'GOVERNANCE.MD' in repo_files:
            required_docs['GOVERNANCE.md'] = 1

        # MAINTAINERS or MAINTAINERS.md (required for incubating)
        if 'MAINTAINERS' in repo_files or 'MAINTAINERS.MD' in repo_files:
            required_docs['MAINTAINERS'] = 1

        # CODE_OF_CONDUCT.md (required for incubating)
        if 'CODE_OF_CONDUCT.MD' in repo_files or 'CODE-OF-CONDUCT.MD' in repo_files:
            required_docs['CODE_OF_CONDUCT.md'] = 1

        # CONTRIBUTING.md (required for incubating)
        if 'CONTRIBUTING.MD' in repo_files:
            required_docs['CONTRIBUTING.md'] = 1

        return required_docs
    except Exception as e:
        print(f"warning: could not check governance files: {e}", file=sys.stderr)
        return None


def score_technical_day0(repo_path):
    """Score Day 0 technical criteria (0-100 scale) per general-technical-questions.md

    Based on analysis of 8 sandbox applications (mean: 77.1, median: 75.5):
    - Design Documentation: 30 pts (architecture, API, dependencies)
    - Security Readiness: 25 pts (SECURITY.md, supply chain, policies)
    - Scope/Roadmap Clarity: 20 pts (README, use cases, target users)
    - Installation Documentation: 15 pts (quick start, deployment guides)
    - CI/CD Maturity: 10 pts (tests, releases, automation)

    Returns: dict with score (0-100), breakdown, and normalized score (0-10)
    """
    try:
        breakdown = {'scope': 0, 'design': 0, 'install': 0, 'security': 0, 'cicd': 0}

        # Get repository contents
        contents = gh_json(['api', f'repos/{repo_path}/contents'])
        if not contents:
            return {'score': 0, 'breakdown': breakdown, 'normalized': 0.0}

        repo_files = [f.get('name', '').upper() for f in contents if f.get('type') == 'file']
        repo_dirs = [f.get('name', '').lower() for f in contents if f.get('type') == 'dir']

        # 1. Scope/Roadmap Clarity (20 pts)
        # Check README quality
        readme = gh_json(['api', f'repos/{repo_path}/readme'])
        if readme and 'content' in readme:
            breakdown['scope'] += 10  # README exists
            # Substantial content indicates clarity
            if len(readme.get('content', '')) > 2000:
                breakdown['scope'] += 10
        elif 'README.MD' in repo_files:
            breakdown['scope'] += 8

        # 2. Design Documentation (30 pts)
        # Check for docs/ folder
        has_docs = 'docs' in repo_dirs
        if has_docs:
            breakdown['design'] += 15
            # Check for architecture documentation in docs/
            try:
                docs_contents = gh_json(['api', f'repos/{repo_path}/contents/docs'])
                if docs_contents:
                    arch_files = [f.get('name', '').lower() for f in docs_contents]
                    if any('architecture' in f or 'design' in f or 'api' in f for f in arch_files):
                        breakdown['design'] += 15
            except:
                pass

        # 3. Installation Documentation (15 pts)
        # Installation section in README or dedicated docs
        if has_docs:
            try:
                docs_contents = gh_json(['api', f'repos/{repo_path}/contents/docs'])
                if docs_contents:
                    install_files = [f.get('name', '').lower() for f in docs_contents]
                    if any('install' in f or 'getting' in f or 'quickstart' in f or 'deployment' in f
                          for f in install_files):
                        breakdown['install'] += 15
                    else:
                        breakdown['install'] += 8  # Has docs, but no install-specific
            except:
                breakdown['install'] += 5
        elif readme:
            breakdown['install'] += 10  # Assume README has install instructions

        # 4. Security Readiness (25 pts)
        # SECURITY.md file
        if 'SECURITY.MD' in repo_files:
            breakdown['security'] += 15

        # Supply chain security indicators
        # Check for .github/dependabot.yml
        try:
            dependabot = gh_json(['api', f'repos/{repo_path}/contents/.github/dependabot.yml'])
            if dependabot:
                breakdown['security'] += 5
        except:
            pass

        # Check for security policy or vulnerability disclosure
        if 'SECURITY.MD' in repo_files or any('security' in d for d in repo_dirs):
            breakdown['security'] += 5

        # 5. CI/CD Maturity (10 pts)
        # Check for GitHub workflows
        try:
            workflows = gh_json(['api', f'repos/{repo_path}/contents/.github/workflows'])
            if workflows:
                workflow_count = len(workflows)
                if workflow_count >= 5:
                    breakdown['cicd'] += 5
                elif workflow_count >= 2:
                    breakdown['cicd'] += 3
                else:
                    breakdown['cicd'] += 2
        except:
            pass

        # Check for releases
        try:
            releases = gh_json(['api', f'repos/{repo_path}/releases', '-q', '.[0:3]'])
            if releases and len(releases) > 0:
                breakdown['cicd'] += 5
        except:
            pass

        total = sum(breakdown.values())

        return {
            'score': total,
            'breakdown': breakdown,
            'normalized': total / 10.0  # Convert 0-100 to 0-10
        }

    except Exception as e:
        print(f"warning: could not score Day 0 technical criteria: {e}", file=sys.stderr)
        return {'score': 0, 'breakdown': {'scope': 0, 'design': 0, 'install': 0, 'security': 0, 'cicd': 0}, 'normalized': 0.0}

def score_application(parsed, conn, issue_number=None):
    """Score application on 5 dimensions - Option B weighted scales

    Returns:
    - community: 0-30 points (30%)
    - technical: 0-30 points (30%)
    - alignment: 0-20 points (20%)
    - governance: 0-15 points (15%)
    - uniqueness: 0-5 points (5%)
    Total: 0-100 points
    """
    scores = {
        'alignment': 10.0,      # Default neutral (50% of 20)
        'uniqueness': 2.5,      # Default neutral (50% of 5)
        'community': 15.0,      # Default neutral (50% of 30)
        'technical': 15.0,      # Default neutral (50% of 30)
        'governance': 7.5,      # Default neutral (50% of 15)
    }

    # Alignment (0-20 points): CNCF mission fit
    if parsed.get('description'):
        cloud_native_keywords = ['kubernetes', 'cloud', 'container', 'microservice', 'observability', 'cloud-native']
        keyword_count = sum(1 for kw in cloud_native_keywords if kw in parsed['description'].lower())
        # Scale: 0 keywords = 5/20, 6+ keywords = 20/20
        scores['alignment'] = min(20, 5 + (keyword_count * 2.5))

    # Technical (0-30 points): Enhanced with Day 0 criteria scoring
    if parsed.get('repo_url'):
        try:
            repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')
            day0_result = score_technical_day0(repo_path)
            # Day 0 returns 0-100, normalize to 0-30
            scores['technical'] = (day0_result['score'] / 100.0) * 30
        except Exception as e:
            print(f"warning: could not score Day 0 technical: {e}", file=sys.stderr)
            scores['technical'] = 15.0  # Neutral default

    # Community (0-30 points): Enhanced with momentum scoring
    if parsed.get('repo_url'):
        try:
            repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')
            momentum = assess_community_momentum(repo_path)
            # Momentum returns 0-100, normalize to 0-30
            scores['community'] = (momentum['score'] / 100.0) * 30
        except Exception as e:
            print(f"warning: could not score community: {e}", file=sys.stderr)
            scores['community'] = 9.0  # Low default if check fails

    # Governance (0-15 points): License + artifacts (CA does NOT affect score)
    gov_score = 0

    # License validation with content parsing
    if parsed.get('repo_url'):
        try:
            repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')
            license_check = validate_license_content(repo_path)
            # Convert 0-100 score to 0-4.5 points (30% of 15)
            gov_score += (license_check.get('score', 0) / 100.0) * 4.5
        except Exception as e:
            print(f"warning: could not validate license: {e}", file=sys.stderr)
            # Fallback to basic check
            if parsed.get('license'):
                if 'apache' in parsed['license'].lower():
                    gov_score += 4.5
                else:
                    gov_score += 1.5

    # NOTE: CA check removed from governance scoring - administrative only

    # Check governance artifacts if repo URL available
    if parsed.get('repo_url'):
        try:
            repo_path = urlparse(parsed['repo_url']).path.strip('/').removesuffix('.git')
            gov_artifacts = check_governance_artifacts(repo_path)

            if gov_artifacts:
                # MAINTAINERS file = 1.5 points
                if gov_artifacts['MAINTAINERS']:
                    gov_score += 1.5

                # CODE_OF_CONDUCT = 0.75 points
                if gov_artifacts['CODE_OF_CONDUCT.md']:
                    gov_score += 0.75

                # GOVERNANCE.md = 0.75 points
                if gov_artifacts['GOVERNANCE.md']:
                    gov_score += 0.75

                # CONTRIBUTING.md = 0.75 points
                if gov_artifacts['CONTRIBUTING.md']:
                    gov_score += 0.75
        except Exception as e:
            print(f"warning: could not check governance artifacts: {e}", file=sys.stderr)

    scores['governance'] = min(15, gov_score)

    # Uniqueness (0-5 points): Least critical
    # Simple heuristic: check if similar projects exist in category
    # Default to neutral (2.5) - detailed comparison would query database
    scores['uniqueness'] = 2.5

    return scores

def calculate_weighted_score(scores):
    """Calculate weighted overall score - Option B: Balanced Community + Technical

    Weights (total 100 points):
    - Community: 30% (30 points) - Hard requirement, strongest predictor of success
    - Technical: 30% (30 points) - Quality bar (Day 0 sub-criteria)
    - Alignment: 20% (20 points) - CNCF mission fit (binary gate)
    - Governance: 15% (15 points) - Basic requirements at sandbox
    - Uniqueness: 5% (5 points) - Least critical, overlap acceptable

    Scores are on 0-100 scale, already weighted appropriately:
    - Community: 0-30
    - Technical: 0-30
    - Alignment: 0-20
    - Governance: 0-15
    - Uniqueness: 0-5
    """
    # Scores are already weighted, just sum them
    total = (
        scores.get('community', 0) +
        scores.get('technical', 0) +
        scores.get('alignment', 0) +
        scores.get('governance', 0) +
        scores.get('uniqueness', 0)
    )
    return total

def check_hard_minimums(scores):
    """Check hard minimum requirements (auto-close if fails)

    Hard minimums:
    - Community >= 18/30 (60%) - enforces 3+ maintainer requirement
    - Technical >= 15/30 (50%) - basic quality bar
    - Alignment >= 10/20 (50%) - must fit CNCF mission

    Returns: (passes, failures)
    """
    failures = []

    if scores.get('community', 0) < 18:
        failures.append(f"Community score {scores.get('community', 0):.1f}/30 below minimum 18/30 (60%)")

    if scores.get('technical', 0) < 15:
        failures.append(f"Technical score {scores.get('technical', 0):.1f}/30 below minimum 15/30 (50%)")

    if scores.get('alignment', 0) < 10:
        failures.append(f"Alignment score {scores.get('alignment', 0):.1f}/20 below minimum 10/20 (50%)")

    return len(failures) == 0, failures

def generate_recommendation(overall_score, scores):
    """Map score to recommendation (0-100 scale)

    Thresholds:
    - >= 80: STRONG YES
    - >= 70: YES (accept)
    - >= 60: NEUTRAL (needs discussion)
    - >= 50: NO
    - < 50: STRONG NO

    Also checks hard minimums - auto-close if any fail
    """
    # Check hard minimums first
    passes_minimums, minimum_failures = check_hard_minimums(scores)

    if not passes_minimums:
        return 'strong_no'  # Failed hard minimums

    # Apply score-based thresholds
    if overall_score >= 80:
        return 'strong_yes'
    elif overall_score >= 70:
        return 'yes'
    elif overall_score >= 60:
        return 'neutral'
    elif overall_score >= 50:
        return 'no'
    else:
        return 'strong_no'

def generate_evaluation_report(app_data, parsed, auto_close, auto_close_reasons, scores, recommendation):
    """Generate markdown evaluation report"""
    overall_score = calculate_weighted_score(scores)  # Use weighted scoring
    timestamp = datetime.now(timezone.utc).isoformat()

    # Create slug from project name
    slug = re.sub(r'[^a-z0-9]+', '-', (parsed.get('project_name') or 'unknown').lower()).strip('-')
    date_str = datetime.now(timezone.utc).strftime('%Y-%m-%d')

    if auto_close:
        content = f"""# Sandbox Evaluation: {parsed.get('project_name', 'Unknown')}

**Application:** {app_data['url']}
**Evaluated:** {timestamp}
**Overall Score:** {overall_score:.1f}/100 ⚠️ NOT ELIGIBLE - BLOCKED
**Recommendation:** STRONG NO (does not meet basic criteria)
**Auto-Close:** ⚠️ YES - RECOMMEND IMMEDIATE CLOSURE

## Critical Blockers

{chr(10).join(f'❌ **{reason}**' for reason in auto_close_reasons)}

**Required to proceed:** Address blocker(s) above before reapplying.

## Scores (Calculated for Informational Purposes)

**Note:** Scores below show project quality. This application is NOT ELIGIBLE due to blocker(s) above.

| Criterion | Score | Weight | Status | Details |
|-----------|-------|--------|--------|---------|
| **Community** | {scores['community']:.1f}/30 | 30% | {'⚠️ BLOCKED' if any('ORG' in r or 'MAINTAINER' in r for r in auto_close_reasons) else '✅ PASS'} | Maintainers, contributors, adopters |
| **Technical** | {scores['technical']:.1f}/30 | 30% | {'✅ STRONG' if scores['technical'] >= 24 else '✅ PASS' if scores['technical'] >= 15 else '⚠️ WEAK'} | Architecture, docs, Day 0 quality |
| **Alignment** | {scores['alignment']:.1f}/20 | 20% | {'✅ PASS' if scores['alignment'] >= 10 else '⚠️ WEAK'} | CNCF mission fit |
| **Governance** | {scores['governance']:.1f}/15 | 15% | {'✅ PASS' if scores['governance'] >= 7.5 else '⚠️ WEAK'} | License, basic docs |
| **Uniqueness** | {scores['uniqueness']:.1f}/5 | 5% | {'✅ PASS' if scores['uniqueness'] >= 2.5 else '⚠️ LOW'} | Differentiation |
| **Total** | **{overall_score:.1f}/100** | **100%** | ❌ **NOT ELIGIBLE** | Blocked by critical failure(s) |

## What This Project Needs

**To become eligible, address the blocker(s) above.**

{chr(10).join(f'{idx+1}. {reason}' for idx, reason in enumerate(auto_close_reasons))}

**If blocker(s) are resolved:**
- Projected score: {overall_score:.1f}/100
- Expected outcome: {'→ ACCEPT' if overall_score >= 70 else '→ NEUTRAL (likely need to improve governance/community)' if overall_score >= 60 else '→ DEFER (needs significant improvement beyond blockers)'}

## Recommended Action
Close this issue with a polite comment explaining:
1. Specific blocker(s) that must be addressed
2. Path forward for reapplication
3. Resources: #toc and #maintainers-circle Slack channels

---
*Generated by toc-sandbox-evaluate v2.1 (shows all scores even when blocked)*
*For TOC internal use only - do not post publicly*
"""
    else:
        # Check hard minimums for reporting
        passes_minimums, minimum_failures = check_hard_minimums(scores)

        content = f"""# Sandbox Evaluation: {parsed.get('project_name', 'Unknown')}

**Application:** {app_data['url']}
**Evaluated:** {timestamp}
**Overall Score:** {overall_score:.1f}/100
**Recommendation:** {recommendation.upper().replace('_', ' ')}
**Auto-Close:** No

## Scores (Option B: Balanced Community + Technical)

| Criterion | Score | Weight | Details |
|-----------|-------|--------|---------|
| **Community** | {scores['community']:.1f}/30 | 30% | Maintainers, contributors, adopters |
| **Technical** | {scores['technical']:.1f}/30 | 30% | Architecture, docs, Day 0 quality |
| **Alignment** | {scores['alignment']:.1f}/20 | 20% | CNCF mission fit |
| **Governance** | {scores['governance']:.1f}/15 | 15% | License, basic docs |
| **Uniqueness** | {scores['uniqueness']:.1f}/5 | 5% | Differentiation |
| **Total** | **{overall_score:.1f}/100** | **100%** | |

**Hard Minimums Check:**
{chr(10).join(f'- ❌ {failure}' for failure in minimum_failures) if minimum_failures else '- ✅ All hard minimums passed'}

**Acceptance Thresholds:**
- ≥ 80/100: STRONG YES
- ≥ 70/100: YES (accept)
- ≥ 60/100: NEUTRAL
- ≥ 50/100: NO
- < 50/100: STRONG NO

## Project Information
- Repository URL: {parsed.get('repo_url', 'N/A')}
- License: {parsed.get('license', 'N/A')}
- Description: {parsed.get('description', 'N/A')[:200]}...

## Next Steps
- Manual TOC review recommended
- Compare to similar projects in landscape category
- Review adopters and production usage

---
*Generated by toc-sandbox-evaluate v2.0 (Option B: Community 30%, Technical 30%, Alignment 20%, Governance 15%, Uniqueness 5%)*
*For TOC internal use only - do not post publicly*
"""

    # Write report
    report_path = EVAL_DIR / f"{date_str}-{slug}.md"
    report_path.write_text(content)

    return report_path, overall_score

def store_evaluation(app_data, parsed, auto_close, auto_close_reasons, scores, recommendation, overall_score):
    """Store evaluation in database"""
    if not DB_PATH.exists():
        print(f"warning: database not found at {DB_PATH}, skipping storage", file=sys.stderr)
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO sandbox_evaluations (
            application_url, project_name,
            alignment_score, uniqueness_score, community_score,
            technical_score, governance_score, overall_score,
            recommendation, auto_close_recommended, auto_close_reasons,
            strengths, concerns, similar_projects,
            agent_version, model_used
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        app_data['url'], parsed.get('project_name', 'Unknown'),
        scores['alignment'], scores['uniqueness'], scores['community'],
        scores['technical'], scores['governance'], overall_score,
        recommendation, auto_close, json.dumps(auto_close_reasons),
        json.dumps(['Preliminary evaluation']),
        json.dumps(['Full implementation pending']),
        json.dumps([]),
        'v1.0', os.environ.get('MODEL', 'claude-sonnet-4-6')
    ))

    conn.commit()
    conn.close()

def main():
    if len(sys.argv) < 2:
        print("Usage: evaluate.py <issue_url>", file=sys.stderr)
        sys.exit(1)

    issue_url = sys.argv[1]

    print(f"Evaluating: {issue_url}")

    # Fetch application
    app_data = fetch_application(issue_url)
    parsed = parse_application(app_data['body'])

    # Extract issue number for contribution agreement check
    issue_number = app_data.get('number')

    # Check auto-close (enhanced with Phase 1 critical checks)
    auto_close, auto_close_reasons = check_auto_close(app_data, parsed, issue_number)

    # ALWAYS calculate scores (even if auto-close flagged)
    # This allows TOC to see project quality even when blockers prevent acceptance
    conn = sqlite3.connect(DB_PATH) if DB_PATH.exists() else None
    scores = score_application(parsed, conn, issue_number)
    overall_score = calculate_weighted_score(scores)  # Use weighted scoring

    if auto_close:
        print(f"Auto-close flagged ({len(auto_close_reasons)} blocker(s)) - scores calculated but NOT ELIGIBLE")
        recommendation = 'strong_no'  # Blocked projects get CLOSE recommendation
    else:
        recommendation = generate_recommendation(overall_score, scores)  # Pass scores for hard minimum check

    if conn:
        conn.close()

    # Generate report
    report_path, _ = generate_evaluation_report(
        app_data, parsed, auto_close, auto_close_reasons, scores, recommendation
    )

    # Store in database
    try:
        store_evaluation(app_data, parsed, auto_close, auto_close_reasons,
                        scores, recommendation, overall_score)
    except Exception as e:
        print(f"warning: could not store evaluation: {e}", file=sys.stderr)

    print(f"Evaluation complete: {report_path}")
    print(f"Recommendation: {recommendation} ({overall_score:.1f}/100)")

if __name__ == '__main__':
    main()
