"""
Coordinator — decides which sources to query and orchestrates the search.

The coordinator:
1. Takes a topic/query
2. Determines which sources are relevant
3. Runs all relevant searches in parallel (where possible)
4. Returns aggregated results
"""
import concurrent.futures
from typing import Optional
from .sources import get_source, get_all_sources
from .sources.base import SearchResults


class ResearchCoordinator:
    """
    Orchestrates competitive research across multiple sources.
    
    Usage:
        coord = ResearchCoordinator()
        results = coord.research("API integration", sources=["aa_docs", "uipath_forum", "camunda_forum"])
    """

    def __init__(self, max_workers: int = 4):
        self.max_workers = max_workers
        self._all_sources = get_all_sources()

    @property
    def available_sources(self) -> dict:
        return dict(self._all_sources)

    def research(
        self,
        topic: str,
        sources: Optional[list] = None,
        max_per_source: int = 15
    ) -> dict:
        """
        Execute research across specified (or all available) sources.
        
        Returns: dict mapping source_key → SearchResults
        """
        if sources is None:
            sources = list(self._all_sources.keys())

        results = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {}
            for key in sources:
                if key not in self._all_sources:
                    continue
                future = executor.submit(self._search_source, key, topic, max_per_source)
                futures[future] = key

            for future in concurrent.futures.as_completed(futures):
                key = futures[future]
                try:
                    results[key] = future.result()
                except Exception as e:
                    results[key] = SearchResults(
                        source=key, query=topic,
                        total_results=0, results=[],
                        raw_data={"error": str(e)}
                    )

        return results

    def _search_source(self, key: str, topic: str, max_per_source: int) -> SearchResults:
        adapter = get_source(key)
        return adapter.search(topic, max_results=max_per_source)

    def get_source_summary(self) -> list:
        """Return metadata about all available sources."""
        return [
            {
                "key": key,
                "label": meta["label"],
                "category": meta["category"],
                "description": meta["description"]
            }
            for key, meta in self._all_sources.items()
        ]
