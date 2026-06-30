---
description: Extract real developer pain points from AA forum and competitor forums. Shows what developers are actually struggling with — not what we assume they struggle with. Forum-focused: excludes documentation.
---

# Customer Pain Points — Developer Friction Analysis

When the user asks about developer struggles, friction, complaints, or "what's broken" on a topic, run a forum-focused search. This skill prioritizes forum data over documentation — it answers "what are people complaining about?" rather than "what does the manual say?"

## What to do

1. **Extract the topic** from the user's message.

2. **Run the forum-focused research** (AA docs excluded):
   ```bash
   cd "${CLAUDE_PLUGIN_ROOT}/scripts" && pip install -q requests beautifulsoup4 2>/dev/null && python3 cli.py "THE_TOPIC" --sources aa_forum,uipath_forum,camunda_forum --max-per-source 15 --output output/pain_points.md
   ```

3. **Read the report** and categorize pain points into:
   - **Blockers**: Can't complete the task at all
   - **Friction**: Can do it, but painfully  
   - **Confusion**: Documentation/UX unclear
   - **Missing**: Feature doesn't exist

4. **Add competitive lens**: For each pain point, check if UiPath/Camunda developers have the same problem:
   - If YES → industry-wide issue
   - If NO → AA-specific opportunity to fix

5. **Prioritize** by: volume (how many threads), friction (how many replies), recency (last active), severity.

## Output format

Present findings as:
```markdown
## Pain Points: <topic>

### Critical Blockers
- **<pain point>** (X threads, Y replies)
  - AA: <what AA devs say>
  - UiPath: <same problem or not?>
  - Camunda: <same problem or not?>
  - 💡 Recommendation

### High Friction
...

### Documentation / UX Gaps
...
```
