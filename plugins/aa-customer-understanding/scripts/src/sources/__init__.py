"""
Source registry and initialization.
"""
from .base import BaseAdapter
from .discourse import DiscourseAdapter
from .aa_docs import AADocsAdapter
from .aa_forum import AAForumAdapter


# ── Source Registry ────────────────────────────────────────────
# Add new sources here. Each entry: (key, adapter_instance)
# Adapters are instantiated lazily via get_sources()

SOURCES = {
    "aa_docs": {
        "label": "AA Documentation",
        "category": "official",
        "description": "Automation Anywhere official documentation (Fluid Topics)"
    },
    "aa_forum": {
        "label": "AA Developer Forum",
        "category": "forum",
        "description": "AA Community Forum — developer discussions and pain points"
    },
    "uipath_forum": {
        "label": "UiPath Forum",
        "category": "competitor_forum",
        "description": "UiPath Community Forum (Discourse) — competitor developer discussions"
    },
    "camunda_forum": {
        "label": "Camunda Forum",
        "category": "competitor_forum",
        "description": "Camunda Forum (Discourse) — competitor developer discussions"
    },
}


def get_source(key: str) -> BaseAdapter:
    """Get or create a source adapter by key."""
    if key == "aa_docs":
        return AADocsAdapter()
    elif key == "aa_forum":
        return AAForumAdapter()
    elif key == "uipath_forum":
        return DiscourseAdapter(
            name="uipath_forum",
            label="UiPath Forum",
            base_url="https://forum.uipath.com"
        )
    elif key == "camunda_forum":
        return DiscourseAdapter(
            name="camunda_forum",
            label="Camunda Forum",
            base_url="https://forum.camunda.io"
        )
    else:
        raise ValueError(f"Unknown source: {key}")


def get_all_sources() -> dict:
    """Get all available source keys and metadata."""
    return dict(SOURCES)


def get_sources_for_topic(topic: str, category: str = None) -> list:
    """
    Return list of (key, adapter) tuples relevant for a topic.
    
    Args:
        topic: The search topic
        category: Optional filter — 'official', 'forum', 'competitor_forum', or None for all
    """
    sources = []
    for key, meta in SOURCES.items():
        if category and meta.get("category") != category:
            continue
        try:
            adapter = get_source(key)
            sources.append((key, adapter))
        except Exception:
            continue
    return sources
