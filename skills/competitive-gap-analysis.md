---
name: competitive-gap-analysis
description: |
  Head-to-head comparison of AA vs competitors on a specific feature.
  Identifies where AA is behind, ahead, or has an exploitable opportunity.
triggers:
  - "competitive analysis"
  - "competitor comparison"
  - "how does UiPath handle"
  - "how does Camunda handle"
  - "gap analysis"
  - "competitor feature"
  - "compare with"
sources: [aa_docs, aa_forum, uipath_forum, camunda_forum]
output: competitive_matrix
---

# Competitive Gap Analysis

## Purpose
Direct feature-by-feature comparison: AA vs UiPath vs Camunda. This skill answers "are we winning or losing on this feature?" with data, not opinion.

## What it produces

1. **Feature Parity Matrix** — Side-by-side comparison of capabilities
2. **Developer Sentiment Comparison** — Which platform's developers are happier?
3. **Documentation Quality** — Who documents this feature better?
4. **Community Health** — Engagement, responsiveness, solved vs unsolved
5. **Strategic Gaps** — Where AA can win, where AA is vulnerable

## Workflow

### Step 1: Run full competitive search
```bash
cli.py "<topic>" --max-per-source 10
```

### Step 2: Build the comparison matrix
From the raw results, extract:
- **Documentation volume**: AA docs vs competitor docs/forum on same topic
- **Engagement**: Reply counts, views, solved rates
- **Sentiment**: Pain signal frequency per platform
- **Feature mentions**: What specific capabilities are discussed

### Step 3: Identify the gaps

**AA is behind when:**
- Competitor has more docs/forum threads → more mature feature
- Competitor developers have fewer pain signals → better UX
- Competitor has features AA doesn't mention

**AA is ahead when:**
- AA docs are deeper/more recent
- AA forum shows more solved threads
- Competitor developers wish they had AA's approach

**Exploitable opportunity when:**
- Competitor has high pain signals on something AA does well
- Competitor documentation is weak on something AA does well
- Competitor community is unresponsive (unsolved threads pile up)

## Output Format
```markdown
## Competitive Gap Analysis: <topic>

### Feature Parity
| Capability | AA | UiPath | Camunda | Winner |
|------------|----|--------|---------|--------|
| <capability 1> | ✅ | ✅ | ❌ | AA/UiPath |
| <capability 2> | ⚠️ | ✅ | ✅ | Competitors |

### Developer Sentiment
| Platform | Pain Signal Rate | Avg Replies | Solved Rate |
|----------|-----------------|-------------|-------------|
| AA | XX% | X.X | XX% |
| UiPath | XX% | X.X | XX% |
| Camunda | XX% | X.X | XX% |

### Strategic Recommendations
1. **Exploit**: <competitor weakness AA can attack>
2. **Defend**: <AA weakness competitors might attack>
3. **Build**: <missing capability AA should add>
```
