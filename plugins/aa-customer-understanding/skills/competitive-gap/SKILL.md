---
description: Head-to-head comparison of AA vs UiPath vs Camunda on a specific feature. Identifies where AA is behind, ahead, or has exploitable opportunities. Uses all four data sources.
---

# Competitive Gap Analysis

When the user asks how AA compares to competitors, or "how does UiPath/Camunda handle X," run a competitive gap analysis.

## What to do

1. **Extract the topic** from the user's message.

2. **Run the full competitive search**:
   ```bash
   cd "${CLAUDE_PLUGIN_ROOT}/scripts" && pip install -q requests beautifulsoup4 2>/dev/null && python3 cli.py "THE_TOPIC" --max-per-source 10 --output output/competitive_gap.md
   ```

3. **Read the report** and build a structured comparison:

   **Feature parity matrix:**
   | Capability | AA | UiPath | Camunda | Winner |
   |------------|----|--------|---------|--------|

   **Developer sentiment comparison:**
   | Platform | Pain Signal Rate | Avg Replies | Solved Rate |
   |----------|-----------------|-------------|-------------|

4. **Identify the gaps:**
   - **AA is behind when**: Competitor has more docs/forum threads, fewer pain signals, features AA doesn't mention
   - **AA is ahead when**: AA docs are deeper, forum shows more solved threads, competitor devs wish they had AA's approach
   - **Exploitable opportunity**: Competitor has high pain signals on something AA does well, or weak documentation where AA excels

5. **Present strategic recommendations:**
   - **Exploit**: Competitor weakness AA can attack
   - **Defend**: AA weakness competitors might attack
   - **Build**: Missing capability AA should add
