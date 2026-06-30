#!/usr/bin/env python3
"""
AA Customer Understanding — Holistic customer intelligence for designers.

Usage:
    # Full research across all sources
    python3 cli.py "API integration"
    
    # Specific research angle
    python3 cli.py "Error handling" --sources aa_forum,uipath_forum,camunda_forum
    
    # Deep dive with raw data
    python3 cli.py "Document Automation" --raw --max-per-source 15
    
    # Save report
    python3 cli.py "Agent orchestration" --output output/report.md
    
    # List available sources
    python3 cli.py --list-sources

Skills (invoke specific research angles):
    feature-insight        → Holistic: all sources, full matrix
    customer-pain-points   → Forum-focused: developer friction
    competitive-gap        → Head-to-head: AA vs competitors
    documentation-coverage  → Docs audit: what's missing
    competitor-sentiment    → Radar: competitor developer complaints
"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.coordinator import ResearchCoordinator
from src.synthesizer import MatrixSynthesizer

# Skill presets — each skill targets specific sources for specific output
SKILL_PRESETS = {
    "feature-insight": {
        "sources": ["aa_docs", "aa_forum", "uipath_forum", "camunda_forum"],
        "description": "Holistic: all sources, full competitive matrix"
    },
    "customer-pain-points": {
        "sources": ["aa_forum", "uipath_forum", "camunda_forum"],
        "description": "Forum-focused: developer friction and complaints"
    },
    "competitive-gap": {
        "sources": ["aa_docs", "aa_forum", "uipath_forum", "camunda_forum"],
        "description": "Head-to-head: AA vs competitors on a feature"
    },
    "documentation-coverage": {
        "sources": ["aa_docs", "aa_forum"],
        "description": "Docs audit: what docs say vs what developers ask"
    },
    "competitor-sentiment": {
        "sources": ["uipath_forum", "camunda_forum"],
        "description": "Radar: competitor developer complaints and opportunities"
    },
}


def main():
    parser = argparse.ArgumentParser(
        description="AA Customer Understanding — holistic customer intelligence for designers",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 cli.py "API integration"
  python3 cli.py "Error handling" --skill customer-pain-points
  python3 cli.py "Agent orchestration" --output report.md
        """
    )
    parser.add_argument("topic", nargs="?", help="The topic or feature to research")
    parser.add_argument(
        "--skill", "-s",
        choices=list(SKILL_PRESETS.keys()),
        help="Research angle/skill to apply"
    )
    parser.add_argument(
        "--sources",
        default=None,
        help="Comma-separated source keys (overrides skill preset). Available: aa_docs, aa_forum, uipath_forum, camunda_forum"
    )
    parser.add_argument("--raw", action="store_true", help="Include raw result data in output")
    parser.add_argument("--output", "-o", default=None, help="Write output to file")
    parser.add_argument("--max-per-source", type=int, default=10, help="Max results per source (default: 10)")
    parser.add_argument("--list-sources", action="store_true", help="List available sources and exit")
    parser.add_argument("--list-skills", action="store_true", help="List available skills and exit")

    args = parser.parse_args()

    coord = ResearchCoordinator()

    # List modes
    if args.list_sources:
        print("Available sources:")
        for s in coord.get_source_summary():
            print(f"  {s['key']:<22} [{s['category']:<18}] {s['label']}")
        return

    if args.list_skills:
        print("Available research skills:")
        for name, preset in SKILL_PRESETS.items():
            print(f"  {name:<28} {preset['description']}")
            print(f"    Sources: {', '.join(preset['sources'])}")
        return

    if not args.topic:
        parser.error("Topic is required for research. Use --list-sources or --list-skills to explore.")

    # Resolve sources
    if args.sources:
        sources = args.sources.split(",")
    elif args.skill:
        preset = SKILL_PRESETS[args.skill]
        sources = preset["sources"]
        print(f"🎯 Skill: {args.skill} — {preset['description']}")
    else:
        sources = None  # All sources

    print(f"🔍 Researching: {args.topic}")
    print(f"📡 Sources: {sources or 'all available'} ({args.max_per_source} results each)")
    print(f"⏳ Querying...\n")

    results = coord.research(args.topic, sources=sources, max_per_source=args.max_per_source)

    synth = MatrixSynthesizer()
    matrix = synth.synthesize(args.topic, results, include_raw=args.raw)

    if args.output:
        os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
        with open(args.output, "w") as f:
            f.write(matrix)
        print(f"✅ Report written to {args.output}")
    else:
        print(matrix)


if __name__ == "__main__":
    main()
