---
name: customer-pain-points
description: |
  Extract real developer pain points from AA forum and competitor forums.
  Shows what developers are actually struggling with — not what we assume they struggle with.
triggers:
  - "pain points"
  - "what are developers struggling with"
  - "customer friction"
  - "developer complaints"
  - "what's broken"
  - "common issues"
sources: [aa_forum, uipath_forum, camunda_forum]
output: pain_point_report
---

# Customer Pain Points — Developer Friction Analysis

## Purpose
Go deep on what's actually frustrating developers. This skill prioritizes forum data over documentation — it answers "what are people complaining about?" rather than "what does the manual say?"

## What it produces

1. **Pain Point Ranking** — Most common pain signals ranked by frequency
2. **Real Quotes** — Actual developer quotes (anonymized, summarized)
3. **Friction Patterns** — Recurring themes: auth issues, documentation gaps, unexpected behavior
4. **Competitor Comparison** — Same pain point on UiPath/Camunda: better, worse, or same?
5. **Severity Assessment** — Is this a blocker or a papercut?

## Workflow

### Step 1: Run forum-focused search
```bash
cli.py "<topic>" --sources aa_forum,uipath_forum,camunda_forum --max-per-source 15
```

Note: AA Docs is EXCLUDED — this skill is about what developers actually experience, not what docs prescribe.

### Step 2: Extract pain signals
From the synthesized report, extract:
- Snippets containing pain keywords: "error", "fail", "doesn't work", "how do I", "missing", "confusing"
- High-reply threads (indicates high friction — many people have the same problem)
- Unsolved threads (indicates the platform doesn't have a good answer)

### Step 3: Categorize and prioritize
Group pain points into:
- **Blockers**: Can't complete the task at all
- **Friction**: Can do it, but painfully
- **Confusion**: Documentation/UX unclear
- **Missing**: Feature doesn't exist

### Step 4: Competitive lens
For each pain point category, check: do UiPath/Camunda developers have the same problem?
- If YES → industry-wide issue, not an AA-specific gap
- If NO → AA-specific opportunity to fix

## Output Format
```markdown
## Pain Points: <topic>

### Critical Blockers
- **<pain point>** (X threads, Y replies)
  - AA: <what AA devs say>
  - UiPath: <same problem or not>
  - Camunda: <same problem or not>
  - 💡 Recommendation: <what to do>

### High Friction
...

### Confusion / Docs Gap
...
```

## Example
```
Topic: "API Task timeout"
→ AA Forum: 23 threads about timeouts, top reply: "there's no way to increase the timeout"
→ UiPath Forum: Timeout configurable in Integration Service
→ Camunda Forum: Job worker timeout is configurable per task
→ Pain point: AA's fixed timeout is a competitive disadvantage
→ Recommendation: Expose timeout configuration in API Task editor
```
