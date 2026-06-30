---
description: Holistic feature research across all sources. Use when a designer needs to understand a feature from every angle before designing. Searches AA docs, AA forum, UiPath forum, and Camunda forum.
---

# Feature Insight — Holistic Customer Understanding

When the user asks about a feature or topic (e.g., "I'm working on API Task error handling"), run a comprehensive research query across all four data sources.

## What to do

1. **Extract the topic** from what the user said. If they shared a story, brief, or multiple sentences, distill it to the core topic (2-5 words).

2. **Run the research script**:
   ```bash
   cd "${CLAUDE_PLUGIN_ROOT}/scripts" && pip install -q requests beautifulsoup4 2>/dev/null && python3 cli.py "THE_TOPIC" --max-per-source 10 --output output/research.md
   ```
   This queries AA Docs, AA Forum, UiPath Forum, and Camunda Forum in parallel and produces a matrix report.

3. **Read the report** (`output/research.md`) and present to the designer:
   - **The headline** — the single most important finding (one sentence)
   - **Documentation coverage** — what AA docs say, what's well-documented vs missing
   - **Developer pain points** — what developers are actually struggling with, with real quotes
   - **Competitive positioning** — how UiPath and Camunda handle this feature, where AA is ahead/behind
   - **Designer implications** — actionable takeaways for their current task

4. **Surface what's uncomfortable.** Do NOT just echo data. Find the claim that challenges assumptions:
   - Where are competitor developers happier than AA developers on this feature?
   - Where do AA docs say one thing but the forum tells a different story?
   - What pattern shows up across ALL forums (universal pain point)?
   - Where is AA genuinely behind a competitor?

## Source details

| Source | What it tells you |
|--------|-------------------|
| AA Docs | Official documentation depth and quality |
| AA Forum | Real developer mental models and friction |
| UiPath Forum | Competitor developer sentiment |
| Camunda Forum | Process orchestration competitor intelligence |
