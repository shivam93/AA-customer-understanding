# AA Customer Understanding Plugin

> **One plugin. Four data surfaces. Five research angles.**
>
> Holistic customer intelligence for Automation Anywhere designers.

---

## What it does

When a designer is working on a feature, this plugin pulls insights from:

| Source | Data | What it reveals |
|--------|------|----------------|
| **AA Documentation** | Official docs | What AA officially says about the feature |
| **AA Developer Forum** | Developer discussions | Real pain points, mental models, friction areas |
| **UiPath Forum** | Competitor discussions | How competitors handle it, what their devs complain about |
| **Camunda Forum** | Competitor discussions | BPM/process automation competitor intelligence |

## Five Research Angles

| Skill | Command | What it answers |
|-------|---------|-----------------|
| **Feature Insight** | `--skill feature-insight` | "Tell me everything about this feature" |
| **Customer Pain Points** | `--skill customer-pain-points` | "What are developers struggling with?" |
| **Competitive Gap** | `--skill competitive-gap` | "How do we compare to UiPath and Camunda?" |
| **Documentation Coverage** | `--skill documentation-coverage` | "Where are our docs falling short?" |
| **Competitor Sentiment** | `--skill competitor-sentiment` | "What are competitor developers unhappy about?" |

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Full research
python3 cli.py "API integration"

# Specific angle
python3 cli.py "Error handling" --skill customer-pain-points

# Save to file
python3 cli.py "Document Automation" --output output/report.md

# Explore
python3 cli.py --list-skills
python3 cli.py --list-sources
```

## How it works

```
Designer's question
        │
        ▼
   Skill selection (which research angle?)
        │
   ┌────┼────┬────────┐  ← Parallel queries
   ▼    ▼    ▼        ▼
 AA    AA   UiPath  Camunda
 Docs  Forum Forum   Forum
   │    │    │        │
   └────┼────┴────────┘
        ▼
   Synthesizer → Matrix report
   (pain points, competitive positioning, designer implications)
```

## Plugin Structure

```
AA-customer-understanding/
├── plugin.json              ← Anthropic plugin manifest
├── cli.py                   ← CLI entry point
├── requirements.txt
├── skills/                  ← Specialized research skills
│   ├── feature-insight.md
│   ├── customer-pain-points.md
│   ├── competitive-gap-analysis.md
│   ├── documentation-coverage.md
│   └── competitor-sentiment.md
└── src/
    ├── coordinator.py       ← Multi-source orchestrator
    ├── synthesizer.py        ← Report generator
    └── sources/              ← Data source adapters
        ├── base.py
        ├── discourse.py      ← UiPath + Camunda
        ├── aa_docs.py        ← AA documentation
        ├── aa_forum.py       ← AA developer forum
        └── __init__.py
```

## Adding a Source

1. Create adapter in `src/sources/` (extend `BaseAdapter`)
2. Register in `src/sources/__init__.py`
3. Add metadata to `plugin.json` → `source_config`
4. Done — tools and synthesizer pick it up automatically

## Rate Limits

This plugin is read-only research on public forums and documentation. It respects:
- 1.0–2.5 second delay between requests
- Maximum 4 parallel requests
- Guest-accessible content only
- robots.txt compliance

## Credits

Built by Shivam Bhatnagar for the Automation Anywhere design team.
