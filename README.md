# AA Customer Understanding — Claude Code Plugin Marketplace

> **Paste this repo URL into Claude Code's plugin directory to install.**
>
> `shivam93/AA-customer-understanding`

## What's inside

One plugin with five specialized research skills for Automation Anywhere designers:

| Skill | Namespace | What it does |
|-------|-----------|-------------|
| Feature Insight | `/aa-customer-understanding:feature-insight` | Holistic: all sources, full competitive matrix |
| Customer Pain Points | `/aa-customer-understanding:customer-pain-points` | Forum-focused: developer friction and complaints |
| Competitive Gap | `/aa-customer-understanding:competitive-gap` | Head-to-head: AA vs UiPath vs Camunda |
| Documentation Coverage | `/aa-customer-understanding:documentation-coverage` | Docs audit: what docs say vs what developers ask |
| Competitor Sentiment | `/aa-customer-understanding:competitor-sentiment` | Radar: competitor developer complaints |

## Data sources queried

- **AA Documentation** (docs.automationanywhere.com) — Fluid Topics
- **AA Developer Forum** (community.automationanywhere.com) — SearchUnify API
- **UiPath Forum** (forum.uipath.com) — Discourse API
- **Camunda Forum** (forum.camunda.io) — Discourse API

## Installation

1. In Claude Code: `/plugin marketplace add shivam93/AA-customer-understanding`
2. Then: `/plugin install aa-customer-understanding@AA Customer Understanding`
3. Try: `/aa-customer-understanding:feature-insight API integration`

## Manual testing

```bash
cd plugins/aa-customer-understanding/scripts
pip install -r requirements.txt
python3 cli.py "API integration"
```

## Credits

Built by Shivam Bhatnagar for the Automation Anywhere design team.
