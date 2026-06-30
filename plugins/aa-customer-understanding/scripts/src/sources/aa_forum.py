"""
AA Forum Adapter — searches the Automation Anywhere Community Forum.

Uses SearchUnify API (discovered in the existing scraping kit).
Credentials are public, embedded in the forum's page JavaScript for guest search.

API: POST https://aa281903p.searchunify.com/search/searchResultByPost
"""
import time
from typing import Optional
from .base import BaseAdapter, SearchResult, SearchResults


class AAForumAdapter(BaseAdapter):
    """Adapter for AA Community Forum via SearchUnify API."""

    name = "aa_forum"
    label = "AA Developer Forum"

    SEARCH_API = "https://aa281903p.searchunify.com/search/searchResultByPost"
    UID = "1a7278bd-082e-11ed-b5d2-0242ac12000f"
    ACCESS_TOKEN = "5ddd5c1be3dff30983a6050734eef7e8"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.session.headers.update({
            "Content-Type": "application/json",
            "Origin": "https://community.automationanywhere.com",
            "Referer": "https://community.automationanywhere.com/search",
        })

    def can_handle(self, topic: str) -> bool:
        return True

    def search(self, query: str, max_results: int = 20) -> SearchResults:
        self.polite_sleep()

        payload = {
            "searchString": query,
            "exactPhrase": "",
            "uid": self.UID,
            "accessToken": self.ACCESS_TOKEN,
            "pageNo": 1,
            "from": 0,
            "resultsPerPage": max_results,
            "pageSize": max_results,
            "sortby": "_score",
            "orderBy": "desc",
            "react": 1,
            "aggregations": [],
            "withOneOrMore": "",
            "withoutTheWords": "",
            "language": "",
            "versionResults": True,
        }

        try:
            resp = self.session.post(self.SEARCH_API, json=payload, timeout=30)
            resp.raise_for_status()
            data = resp.json()
        except Exception as e:
            return SearchResults(
                source=self.name, query=query,
                total_results=0, results=[],
                raw_data={"error": str(e)}
            )

        result_block = data.get("result", {})
        hits = result_block.get("hits", [])
        total = result_block.get("total", 0)

        results = []
        for hit in hits:
            href = hit.get("href", "")
            if not href:
                continue

            # Title: check multiple possible locations in the highlight object
            title = self._extract_title(hit)

            # Clean snippet — strip SearchUnify highlight markers
            snippet = self._extract_snippet(hit)

            results.append(self._make_result(
                title=title,
                url=href if href.startswith("http") else f"https://community.automationanywhere.com{href}",
                snippet=snippet,
                date=hit.get("indexedDate"),
                reply_count=0,
                relevance_score=float(hit.get("_score", 0)),
                tags=[hit.get("sourceLabel", "")],
                has_accepted_answer=str(hit.get("solved", "")).lower() == "solved"
            ))

            if len(results) >= max_results:
                break

        return SearchResults(
            source=self.name, query=query,
            total_results=total, results=results,
            raw_data={"hits_returned": len(hits)}
        )

    def _extract_title(self, hit: dict) -> str:
        """Extract the actual thread title from a SearchUnify hit."""
        hl = hit.get("highlight") or {}
        
        # Try multiple title locations in priority order
        title_sources = [
            hl.get("title.en"),
            hl.get("TitleToDisplayString"),
            hl.get("TitleToDisplay"),
        ]
        
        for source in title_sources:
            if source:
                title = source[0] if isinstance(source, list) else str(source)
                # Strip highlight markers
                title = title.replace("___su-highlight-start___", "").replace("___su-highlight-end___", "")
                if title and title not in ("question", "article", "conversation"):
                    return title[:200]

        # Fallback: extract from URL slug
        href = hit.get("href", "")
        if href:
            slug = href.rstrip("/").split("/")[-1]
            title = slug.replace("-", " ").strip()
            return title[:200]
        
        return hit.get("objName", "Untitled")

    def _extract_snippet(self, hit: dict) -> str:
        """Extract a clean text snippet, stripping SearchUnify highlight markers."""
        import re
        hl = hit.get("highlight") or {}
        
        for key in ("summary.en", "body.en", "SummaryToDisplay"):
            vals = hl.get(key)
            if vals:
                text = " ".join(vals) if isinstance(vals, list) else str(vals)
                text = re.sub(r"___su-highlight-(start|end)___", "", text)
                text = re.sub(r"<[^>]+>", "", text)  # strip HTML
                text = re.sub(r"\s+", " ", text).strip()
                if len(text) > 50:
                    return text[:350]
        
        return ""
