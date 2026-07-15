# Dynamic Updates (Nightly)

**As applications move to Upcoming column:**

The nightly sandbox monitoring workflow should:

1. **Query Project Board #14** for applications in "Upcoming" column
2. **Compare** against last known state (`telemetry/upcoming-apps-state.json`)
3. **If new applications found:**
   - Find open tracking issue for next review (label: `sandbox`, `toc-meeting`)
   - Run evaluation on new application
   - Update tracking issue with new application row(s)
   - Update summary statistics
   - Post comment notification

**State Tracking:**

```json
{
  "last_check": "2026-06-19T22:00:00Z",
  "upcoming_apps": [
    {"number": 452, "title": "[Sandbox] Conveyor CI", "url": "..."},
    {"number": 472, "title": "[Sandbox] DocBrain", "url": "..."}
  ],
  "tracking_issue": 167
}
```

**Project Board Query:**

```bash
# Get items in Upcoming column from CNCF Project Board #14
gh api graphql -f query='
  query {
    organization(login: "cncf") {
      projectV2(number: 14) {
        items(first: 100) {
          nodes {
            content {
              ... on Issue {
                number
                title
                url
                repository { nameWithOwner }
              }
            }
            fieldValueByName(name: "Status") {
              ... on ProjectV2ItemFieldSingleSelectValue {
                name
              }
            }
          }
        }
      }
    }
  }
' --jq '.data.organization.projectV2.items.nodes[] | 
        select(.fieldValueByName.name == "Upcoming") | 
        .content | {number, title, url}'
```

**Update Implementation:**

```python
def update_tracking_issue_with_new_apps():
    """Add newly-moved applications to open tracking issue"""
    
    # 1. Query Project Board #14 for Upcoming applications
    upcoming_apps = query_project_board_upcoming()
    
    # 2. Load previous state
    state_file = 'telemetry/upcoming-apps-state.json'
    prev_state = load_json(state_file) if exists(state_file) else {'upcoming_apps': []}
    
    # 3. Detect new applications
    prev_numbers = {app['number'] for app in prev_state.get('upcoming_apps', [])}
    new_apps = [app for app in upcoming_apps if app['number'] not in prev_numbers]
    
    if not new_apps:
        return  # No updates needed
    
    # 4. Find open tracking issue
    issues = gh_json(['issue', 'list', '-R', 'cncf/toc-private',
                      '--label', 'sandbox,toc-meeting,review-tracker',
                      '--state', 'open', '--json', 'number,title'])
    
    if not issues:
        print("warning: no open tracking issue found, skipping update")
        return
    
    tracking_issue = issues[0]['number']  # Most recent open tracker
    
    # 5. Evaluate new applications
    evaluations = []
    for app in new_apps:
        print(f"Evaluating newly-added #{app['number']} {app['title']}")
        eval_result = evaluate_application(app['url'])
        evaluations.append({
            'number': app['number'],
            'title': app['title'].replace('[Sandbox] ', ''),
            'blocker': eval_result.get('blocker_type', 'None'),
            'recommendation': 'PROCEED' if not eval_result.get('auto_close') else 'CLOSE',
            'action': eval_result.get('auto_close_reasons', 'Standard review')
        })
    
    # 6. Update tracking issue body
    current_body = gh_json(['issue', 'view', tracking_issue, '-R', 'cncf/toc-private',
                            '--json', 'body'])['body']
    
    # Insert into recommendations table
    updated_body = insert_recommendations_rows(current_body, evaluations)
    
    # Update summary statistics
    updated_body = increment_summary_stats(updated_body, evaluations)
    
    gh_json(['issue', 'edit', tracking_issue, '-R', 'cncf/toc-private',
             '--body', updated_body])
    
    # 7. Post update comment
    blocked = sum(1 for e in evaluations if e['recommendation'].startswith('CLOSE'))
    eligible = len(evaluations) - blocked
    
    comment = f"""## Tracking Issue Updated -- {len(new_apps)} application(s) moved to Upcoming

**Applications added to review queue:**

{chr(10).join(f"- #{e['number']} **{e['title']}**: {e['recommendation']} -- {e['action']}" for e in evaluations)}

**Impact:**
- Total applications: +{len(new_apps)}
- Blocked: +{blocked}
- Eligible: +{eligible}

Recommendations table and summary statistics updated. Detailed evaluations available in `cncf_toc/reports/`.

---
*Auto-updated by nightly sandbox monitoring workflow*
"""
    
    gh_json(['issue', 'comment', tracking_issue, '-R', 'cncf/toc-private',
             '--body', comment])
    
    # 8. Save new state
    save_json(state_file, {
        'last_check': datetime.now(timezone.utc).isoformat(),
        'upcoming_apps': upcoming_apps,
        'tracking_issue': tracking_issue
    })
    
    print(f"Updated tracking issue #{tracking_issue} with {len(new_apps)} new applications")
```

**Table Update Logic:**

```python
def insert_recommendations_rows(body, evaluations):
    """Insert new rows into recommendations table in numerical order"""
    lines = body.split('\n')
    
    # Find recommendations table
    table_start = None
    table_end = None
    for i, line in enumerate(lines):
        if '| # | Issue | Project | Blocker | Recommendation |' in line:
            table_start = i + 2  # Skip header and separator
        elif table_start and line.strip() and not line.startswith('|'):
            table_end = i
            break
    
    if table_start is None:
        return body  # Table not found
    
    # Parse existing rows
    rows = []
    for i in range(table_start, table_end or len(lines)):
        if lines[i].startswith('|'):
            rows.append(lines[i])
    
    # Add new rows
    for eval in evaluations:
        new_row = f"| {len(rows) + 1} | [#{eval['number']}](https://github.com/cncf/sandbox/issues/{eval['number']}) | {eval['title']} | {eval['blocker']} | {eval['recommendation']} |"
        rows.append(new_row)
    
    # Sort by issue number
    rows.sort(key=lambda r: int(r.split('|')[2].split('#')[1].split(']')[0]))
    
    # Renumber
    for i, row in enumerate(rows):
        parts = row.split('|')
        parts[1] = f" {i + 1} "
        rows[i] = '|'.join(parts)
    
    # Replace table section
    lines[table_start:table_end] = rows
    
    return '\n'.join(lines)
```

**Summary Update Logic:**

```python
def increment_summary_stats(body, evaluations):
    """Update summary statistics with new applications"""
    blocked_count = sum(1 for e in evaluations if e['recommendation'].startswith('CLOSE'))
    eligible_count = len(evaluations) - blocked_count
    
    lines = body.split('\n')
    
    # Find and update summary table
    for i, line in enumerate(lines):
        if '| **Total Applications** |' in line:
            parts = line.split('|')
            current = int(parts[2].strip())
            parts[2] = f" {current + len(evaluations)} "
            lines[i] = '|'.join(parts)
        
        elif '| **Blocked (Policy)** |' in line:
            parts = line.split('|')
            current = int(parts[2].strip())
            parts[2] = f" {current + blocked_count} "
            lines[i] = '|'.join(parts)
        
        elif '| **Eligible for Review** |' in line:
            parts = line.split('|')
            current = int(parts[2].strip())
            parts[2] = f" {current + eligible_count} "
            lines[i] = '|'.join(parts)
    
    return '\n'.join(lines)
```

**Integration with Nightly Workflow:**

In `.github/workflows/nightly-sandbox-monitor.yml`:

```yaml
- name: Update tracking issue with new Upcoming apps
  env:
    GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
  run: |
    python3 scripts/update-tracking-issue.py
```
