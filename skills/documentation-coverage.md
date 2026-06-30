---
name: documentation-coverage
description: |
  Audit documentation coverage — compare what AA docs officially say against
  what developers are actually asking on the forum. Find the gaps.
triggers:
  - "documentation gap"
  - "docs coverage"
  - "documentation audit"
  - "what does the documentation say"
  - "is this documented"
  - "docs vs reality"
sources: [aa_docs, aa_forum]
output: docs_gap_report
---

# Documentation Coverage Audit

## Purpose
Find the gap between what AA's official documentation covers and what developers are actually asking about. Every forum question that doesn't have a corresponding docs page is a documentation gap.

## What it produces

1. **Coverage Score** — What % of forum topics have corresponding documentation
2. **Gap List** — Specific topics developers ask about that docs don't cover
3. **Staleness Check** — Docs that haven't been updated vs active forum discussions
4. **Priority Ranking** — Which gaps to fix first (by developer pain + frequency)
5. **Competitor Docs Comparison** — How competitors document the same topics

## Workflow

### Step 1: Query both sources
```bash
cli.py "<topic>" --sources aa_docs,aa_forum --max-per-source 20
```

### Step 2: Cross-reference
For each forum thread:
- Does a corresponding docs page exist?
- If yes: is the docs page recent? Does it answer the question?
- If no: this is a documentation gap

### Step 3: Prioritize
Rank gaps by:
- **Volume**: How many forum threads on this topic?
- **Friction**: How many replies (indicates confusion)?
- **Recency**: Is this a current issue or old?
- **Severity**: Blocker, friction, or papercut?

## Output Format
```markdown
## Documentation Coverage: <topic>

### Coverage Score: XX%
- Forum topics with docs coverage: X/Y
- Docs staleness: X pages last updated > 1 year ago

### Critical Gaps
| Topic | Forum Threads | Total Replies | Last Active | Priority |
|-------|--------------|---------------|-------------|----------|
| <gap 1> | X | Y | Date | HIGH |
| <gap 2> | X | Y | Date | MEDIUM |

### Docs Pages That Need Updates
| Page | Last Updated | Forum Activity Since | Gap |
|------|-------------|---------------------|-----|

### What Competitors Document Better
- UiPath covers <topic> with <details>
- AA docs miss <specific gap>
→ Recommendation: <what to add>
```

## Example
```
Topic: "Credential Vault API"
→ AA Docs: 2 pages, last updated 2024
→ AA Forum: 47 threads, 15 in last 3 months
→ Top gap: "How to rotate credentials programmatically" — 8 threads, no docs
→ Priority: HIGH — security feature, active developer demand
→ Competitors: UiPath has dedicated "Credential Management API" section
```
