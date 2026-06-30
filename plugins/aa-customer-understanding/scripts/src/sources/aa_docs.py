"""
AA Docs Adapter — searches docs.automationanywhere.com (Fluid Topics).

The Fluid Topics platform is a JS SPA — the /search page requires browser rendering.
This adapter:
1. Tries direct HTTP first (fast path — works if content was recently cached)
2. Falls back to browser-based rendering
3. Returns raw_data['needs_browser'] and raw_data['search_url'] when browser is needed
   so the caller (Hermes skill / Anthropic plugin host) can use browser_navigate + browser_snapshot

Key URLs:
  Search: /search?content-lang=en-US&query={query}&sort=relevance
  Topic:  /topic/{slug}
"""
import re
import html as html_mod
from typing import Optional
from .base import BaseAdapter, SearchResult, SearchResults


class AADocsAdapter(BaseAdapter):
    """Adapter for Automation Anywhere documentation portal (Fluid Topics)."""

    name = "aa_docs"
    label = "AA Documentation"

    BASE_URL = "https://docs.automationanywhere.com"
    SEARCH_URL = f"{BASE_URL}/search"

    # Minimum HTML size that indicates actual results (not a SPA shell)
    MIN_RESULT_HTML = 5000

    def can_handle(self, topic: str) -> bool:
        return True

    def search(self, query: str, max_results: int = 20) -> SearchResults:
        """Search AA docs. Falls back to browser mode when SPA shell is detected."""
        self.polite_sleep()
        
        search_url = self._build_search_url(query)
        
        try:
            resp = self.session.get(
                search_url,
                headers={"Accept": "text/html,application/xhtml+xml,*/*"},
                timeout=30
            )
            resp.raise_for_status()
            html_content = resp.text
        except Exception as e:
            return SearchResults(
                source=self.name, query=query,
                total_results=0, results=[],
                raw_data={"error": str(e), "needs_browser": True, "search_url": search_url}
            )

        # Detect SPA shell — if the page is just a loading shell (< 5KB and "Loading"),
        # flag that browser rendering is needed
        is_shell = (
            len(html_content) < self.MIN_RESULT_HTML
            and "Loading application" in html_content
        )

        if is_shell:
            return SearchResults(
                source=self.name, query=query,
                total_results=0, results=[],
                raw_data={
                    "needs_browser": True,
                    "search_url": search_url,
                    "note": "Fluid Topics SPA requires browser rendering. Use browser_navigate + browser_snapshot."
                }
            )

        # Parse results from HTML
        results = self._parse_search_results(html_content, max_results)
        total = self._parse_total_count(html_content)

        return SearchResults(
            source=self.name, query=query,
            total_results=total, results=results,
            raw_data={"html_length": len(html_content), "needs_browser": False}
        )

    def _build_search_url(self, query: str) -> str:
        """Build the Fluid Topics search URL."""
        from urllib.parse import urlencode
        params = {
            "content-lang": "en-US",
            "query": query,
            "sort": "relevance",
        }
        return f"{self.SEARCH_URL}?{urlencode(params)}"

    def parse_from_browser_snapshot(self, query: str, snapshot_text: str, max_results: int = 20) -> SearchResults:
        """
        Parse search results from a browser snapshot (accessibility tree text).
        Use this when the browser tool has rendered the search page.
        
        Args:
            query: The original search query
            snapshot_text: Text from browser_snapshot (full=True) or the page content
            max_results: Max results to extract
        """
        # Browser snapshots contain document titles and snippets in text form
        results = self._parse_search_results(snapshot_text, max_results)
        total = self._parse_total_count(snapshot_text)
        
        return SearchResults(
            source=self.name, query=query,
            total_results=total, results=results,
            raw_data={
                "needs_browser": False,
                "parsing_method": "browser_snapshot"
            }
        )

    def _parse_total_count(self, html_content: str) -> int:
        """Extract total result count from HTML."""
        # Pattern: "804 results" or "1,325 results"
        m = re.search(r'(\d[\d,]*)\s+results?', html_content)
        if m:
            return int(m.group(1).replace(",", ""))
        return 0

    def _parse_search_results(self, html_content: str, max_results: int) -> list:
        """Parse Fluid Topics search results from server-rendered HTML."""
        results = []

        # Unescape HTML entities
        text = html_mod.unescape(html_content)

        # Find result blocks — each result has a link with document title
        # Fluid Topics renders results with specific patterns:
        # 1. The document title is in <a> tags with aria-label or href containing /topic/
        # 2. Snippets appear after the title link
        # 3. Metadata like ft:lastEdition and ft:document_type

        # Strategy: find all document links
        link_pattern = re.finditer(
            r'<a[^>]*href="([^"]*(?:/topic/|/document/)[^"]*)"[^>]*>(.*?)</a>',
            text, re.DOTALL
        )

        seen_urls = set()
        for match in link_pattern:
            href = match.group(1)
            link_text = re.sub(r'<[^>]+>', '', match.group(2)).strip()

            if not link_text or href in seen_urls:
                continue
            seen_urls.add(href)

            # Get snippet — text after the link until next link or metadata
            end_pos = match.end()
            next_section = text[end_pos:end_pos + 800]

            # Clean snippet — extract text between this link and next structural element
            snippet = re.sub(r'<[^>]+>', ' ', next_section)
            snippet = re.sub(r'\s+', ' ', snippet).strip()
            # Truncate at "ft:" metadata or next link
            snippet = re.split(r'(?:ft:|Go to document|Download document)', snippet)[0].strip()[:350]

            # Extract last edition date
            date_match = re.search(r'ft:lastEdition:\s*([A-Z][a-z]{2}\s+\d{1,2},\s+\d{4})', next_section)
            date = date_match.group(1) if date_match else None

            # Full URL
            url = href if href.startswith("http") else f"{self.BASE_URL}{href}"

            results.append(self._make_result(
                title=link_text[:150],
                url=url,
                snippet=snippet,
                date=date,
                relevance_score=1.0 / (len(results) + 1)  # position-based
            ))

            if len(results) >= max_results:
                break

        return results
