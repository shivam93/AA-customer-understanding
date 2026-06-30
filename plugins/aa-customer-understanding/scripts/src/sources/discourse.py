"""
Discourse Forum Adapter — unified adapter for UiPath, Camunda, and any Discourse-based forum.

Discourse has a clean JSON API:
  /search.json?q={query}          → search results
  /latest.json?page=N             → latest topics  
  /c/{slug}.json                  → category topics
  /t/{slug}/{id}.json             → full topic
"""
import json
from typing import Optional
from .base import BaseAdapter, SearchResult, SearchResults


class DiscourseAdapter(BaseAdapter):
    """Generic adapter for any Discourse-based forum."""

    def __init__(self, name: str, label: str, base_url: str, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.label = label
        self.base_url = base_url.rstrip("/")

    def can_handle(self, topic: str) -> bool:
        return True  # Discourse forums are general-purpose

    def search(self, query: str, max_results: int = 20) -> SearchResults:
        self.polite_sleep()
        url = f"{self.base_url}/search.json"
        params = {"q": query}

        try:
            resp = self.session.get(url, params=params, timeout=30)
            resp.raise_for_status()
            data = resp.json()
        except Exception as e:
            return SearchResults(
                source=self.name, query=query,
                total_results=0, results=[],
                raw_data={"error": str(e)}
            )

        posts = data.get("posts", [])
        topics = data.get("topics", [])
        topic_map = {t["id"]: t for t in topics} if topics else {}

        results = []
        seen_ids = set()
        for post in posts:
            tid = post.get("topic_id")
            if not tid or tid in seen_ids:
                continue
            seen_ids.add(tid)

            topic = topic_map.get(tid, {})
            excerpt = post.get("blurb", "")[:300]

            results.append(self._make_result(
                title=topic.get("fancy_title") or topic.get("title", "Untitled"),
                url=f"{self.base_url}/t/{topic.get('slug', '')}/{tid}",
                snippet=excerpt,
                date=post.get("created_at"),
                reply_count=topic.get("posts_count", 0) - 1,
                view_count=topic.get("views", 0),
                like_count=post.get("like_count", 0),
                tags=[t.get("name", "") for t in topic.get("tags", [])],
                has_accepted_answer=topic.get("has_accepted_answer", False),
                relevance_score=float(len(excerpt)) / 300.0
            ))

            if len(results) >= max_results:
                break

        return SearchResults(
            source=self.name, query=query,
            total_results=data.get("grouped_search_result", {}).get("post_ids", []).__len__() or len(posts),
            results=results,
            raw_data={"topics_count": len(topics), "posts_returned": len(posts)}
        )

    def get_topic(self, topic_id: int) -> Optional[dict]:
        """Fetch full topic with all posts."""
        self.polite_sleep()
        url = f"{self.base_url}/t/{topic_id}.json"
        try:
            resp = self.session.get(url, timeout=30)
            resp.raise_for_status()
            return resp.json()
        except Exception:
            return None
