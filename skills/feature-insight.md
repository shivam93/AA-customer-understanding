---
name: feature-insight
description: |
  Master skill for holistic feature research. When a designer needs to understand
  a feature from every angle before designing — what docs say, what developers
  struggle with, what competitors do, and what opportunities exist.

  This is the DEFAULT skill that fires when no specific research angle is specified.
triggers:
  - "research this feature"
  - "customer understanding for"
  - "feature insight"
  - "design research"
  - "holistic view"
  - "tell me everything about"
  - "understand how customers use"
sources: [aa_docs, aa_forum, uipath_forum, camunda_forum]
output: full_matrix
---

# Feature Insight — Holistic Customer Understanding

## Purpose
Give a designer everything they need to know about a feature before they start designing. This is the master skill — it fires the full pipeline across all four sources and produces the most comprehensive report.

## What it produces

1. **Documentation Coverage** — What AA docs say about this feature. Volume, recency, and topical clusters.
2. **Developer Pain Points** — What AA developers are actually struggling with. Real quotes and patterns.
3. **Competitive Landscape** — How UiPath and Camunda handle the same feature. Where they're ahead and where they're behind.
4. **Engagement Metrics** — How much community activity exists around this feature. Is it high-friction or well-understood?
5. **Strategic Opportunities** — What AA can exploit, fix, or improve.
6. **Designer Implications** — Actionable takeaways for the designer's current task.

## Workflow

### Step 1: Accept the topic
The designer provides a feature name, story, or brief. Extract the core topic.

### Step 2: Run the full pipeline
```bash
cli.py "<topic>" --max-per-source 10
```

This queries all four sources in parallel: AA Docs, AA Forum, UiPath Forum, Camunda Forum.

### Step 3: Interpret results for the designer
Read the generated matrix and provide:
- **The headline** — one sentence that captures the most important finding
- **Top 3 pain points** — what developers are actually struggling with
- **Competitive positioning** — where AA stands vs competitors
- **Design implications** — what this means for the designer's task

### Step 4: Surface what's uncomfortable
Don't just echo data. Find the claim that challenges assumptions:
- Where are competitor developers happier than AA developers on this feature?
- Where do AA docs say one thing but the forum tells a different story?
- What pattern shows up across ALL forums (universal pain point)?
- Where is AA genuinely behind a competitor?

## Source Details

| Source | What it tells you | When to prioritize |
|--------|-------------------|--------------------|
| AA Docs | Official documentation depth and quality | Early feature research, understanding what exists |
| AA Forum | Actual developer mental models and friction | Understanding real-world usage, pain points |
| UiPath Forum | Competitor developer sentiment on same feature | Competitive positioning, finding gaps to exploit |
| Camunda Forum | Competitor developer sentiment (BPM-focused) | Understanding process orchestration competitors |

## Example Invocation
```
Designer: "I'm working on improving API Task error handling. What should I know?"

→ Fires feature-insight skill
→ Queries "API Task error handling" across all sources
→ Returns:
  - AA Docs: 47 results, well-documented but scattered across topics
  - AA Forum: Developers confused about try-catch vs error handler package
  - UiPath Forum: Try-catch is universal, but error propagation in orchestrator is pain point
  - Camunda Forum: BPMN error boundary events — different paradigm, cleaner for process errors
  → Key insight: AA's error handling is package-based, competitors use language-native patterns
```
