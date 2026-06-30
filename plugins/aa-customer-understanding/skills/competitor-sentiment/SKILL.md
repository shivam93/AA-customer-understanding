---
description: Passive radar for competitor developer sentiment. Searches UiPath and Camunda forums to find what their developers are unhappy about. Every complaint is a potential opportunity for AA.
---

# Competitor Sentiment Radar

When the user wants to know what competitor developers are saying — their complaints, feature requests, or migration pain — run a competitor-only search. Every unresolved pain point on a competitor forum is a feature opportunity or messaging win for AA.

## What to do

1. **Extract the topic** from the user's message.

2. **Run competitor-only search** (exclude AA sources):
   ```bash
   cd "${CLAUDE_PLUGIN_ROOT}/scripts" && pip install -q requests beautifulsoup4 2>/dev/null && python3 cli.py "THE_TOPIC" --sources uipath_forum,camunda_forum --max-per-source 20 --output output/competitor_sentiment.md
   ```

3. **Read the report** and extract signals:
   - Unsolved threads with multiple replies
   - Pain keywords: "error", "missing", "doesn't work", "limitation", "no documentation"
   - Feature requests (indicates something doesn't exist)
   - Workaround discussions (indicates existing solution is bad)
   - Version migration pain (indicates platform instability)

4. **Cross-reference with AA.** For each competitor pain point:
   - Does AA have a solution? → **Opportunity signal** (highlight in messaging)
   - Are AA developers asking for the same? → **Parity gap** (both are missing it)
   - Does AA do this well? → **Differentiation point** (emphasize in positioning)

5. **Present as a radar report:**
   ```markdown
   ## Competitor Sentiment Radar: <topic>
   
   ### 🔥 Opportunity Signals (AA can win here)
   | Competitor Complaint | Evidence | AA Position | Action |
   
   ### ⚠️ Threat Signals (Competitors ahead)  
   | Competitor Strength | Evidence | AA Gap | Action |
   
   ### 🌐 Industry-Wide Pain Points
   | Pain Point | UiPath | Camunda | AA |
   ```
