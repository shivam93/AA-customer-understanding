---
description: Audit AA documentation coverage for a topic. Compare what official docs say against what developers are asking on the forum. Find documentation gaps.
---

# Documentation Coverage Audit

When the user asks about documentation quality, gaps, or "is this documented," compare AA docs against AA forum discussions. Every forum question without a corresponding docs page is a documentation gap.

## What to do

1. **Extract the topic** from the user's message.

2. **Run the docs-vs-forum comparison**:
   ```bash
   cd "${CLAUDE_PLUGIN_ROOT}/scripts" && pip install -q requests beautifulsoup4 2>/dev/null && python3 cli.py "THE_TOPIC" --sources aa_docs,aa_forum --max-per-source 20 --output output/docs_coverage.md
   ```

3. **Read the report** and compute the coverage score:
   - For each forum thread: does a corresponding docs page exist?
   - If yes: is the docs page recent? Does it answer the question?
   - If no: this is a documentation gap

4. **Prioritize gaps** by:
   - **Volume**: How many forum threads on this topic?
   - **Friction**: How many replies (indicates confusion)?
   - **Recency**: Is this a current issue?
   - **Severity**: Blocker, friction, or papercut?

5. **Present as**:
   ```markdown
   ## Documentation Coverage: <topic>
   
   ### Coverage Score: XX%
   - Forum topics with docs coverage: X/Y
   - Docs staleness: X pages last updated > 1 year ago
   
   ### Critical Gaps (fix these first)
   | Topic | Forum Threads | Replies | Priority |
   |-------|--------------|---------|----------|
   ```
