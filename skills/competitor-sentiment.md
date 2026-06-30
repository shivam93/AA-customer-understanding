---
name: competitor-sentiment
description: |
  Passive radar for competitor developer sentiment. Runs forum searches on
  competitor platforms to find what their developers are unhappy about.
  Every complaint is a potential opportunity for AA.
triggers:
  - "competitor sentiment"
  - "what are UiPath developers saying"
  - "Camunda pain points"
  - "competitor radar"
  - "what are competitors struggling with"
  - "sentiment analysis"
sources: [uipath_forum, camunda_forum]
output: sentiment_report
---

# Competitor Sentiment Radar

## Purpose
Listen to what competitor developers are complaining about. Every unresolved pain point on a competitor forum is a feature opportunity or messaging win for AA.

## What it produces

1. **Complaint Heatmap** — Most complained-about areas on competitor forums
2. **Opportunity Signals** — Complaints where AA has a better answer
3. **Threat Signals** — Competitor features that AA developers are asking for
4. **Trending Topics** — What's heating up on competitor forums right now
5. **Gap Exploitation Guide** — Specific messaging/positioning for each finding

## Workflow

### Step 1: Query competitor forums only
```bash
cli.py "<topic>" --sources uipath_forum,camunda_forum --max-per-source 20
```

### Step 2: Extract negative sentiment signals
Look for:
- Unsolved threads with multiple replies
- Pain keywords: "error", "missing", "doesn't work", "limitation", "no documentation"
- Feature requests (indicates something doesn't exist)
- Workaround discussions (indicates existing solution is bad)
- Version migration pain (indicates platform instability)

### Step 3: Cross-reference with AA
For each competitor pain point, check:
- Does AA have a solution for this? → **Opportunity signal**
- Is AA developers asking for the same thing? → **Parity gap** (both are missing it)
- Is this something AA does well? → **Differentiation point**

### Step 4: Generate the radar report

## Output Format
```markdown
## Competitor Sentiment Radar: <topic>

### Opportunity Signals (AA can win here)
| Competitor Complaint | Evidence | AA Position | Action |
|---------------------|----------|-------------|--------|
| <complaint> | X threads, Y replies | AA handles this better because... | Highlight in marketing/docs |

### Threat Signals (Competitors ahead)
| Competitor Strength | Evidence | AA Gap | Action |
|--------------------|----------|--------|--------|
| <feature AA lacks> | X threads praising it | AA doesn't have this | Consider building |

### Industry-Wide Pain Points (Everyone struggles)
| Pain Point | UiPath | Camunda | AA |
|-----------|--------|---------|-----|
| <universal pain> | N threads | N threads | N threads |

### Trending
- 🔥 <topic> — X new threads this month on UiPath
- 📈 <topic> — growing discussion on Camunda
```

## Example
```
Topic: "Agent orchestration"
→ UiPath: Developers confused about Maestro vs API workflows — 15 new threads
→ Camunda: Agentic Orchestration in 8.8 is exciting but docs are thin — 12 threads
→ Opportunity: AA's Agent Interoperability messaging should target "simplicity"
  because both competitors' developers are complaining about complexity
→ Threat: Camunda 8.8's BPMN-native agent orchestration is technically elegant
  — watch for developer adoption
```
