"""
Competitor Research Plugin — Base Adapter
Abstract base class for all competitor data source adapters.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional
import time
import random
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


@dataclass
class SearchResult:
    """A single result from any source."""
    title: str
    url: str
    snippet: str
    source: str               # "aa_docs", "uipath_forum", etc.
    date: Optional[str] = None
    reply_count: int = 0
    view_count: int = 0
    like_count: int = 0
    tags: list = field(default_factory=list)
    has_accepted_answer: bool = False
    relevance_score: float = 0.0


@dataclass
class SearchResults:
    """Aggregated results from a source query."""
    source: str
    query: str
    total_results: int
    results: list  # list[SearchResult]
    raw_data: Optional[dict] = None


class BaseAdapter(ABC):
    """Base class for all competitor source adapters."""

    name: str = "base"
    label: str = "Base Source"

    def __init__(self, rate_limit: tuple = (1.0, 2.5)):
        self.session = requests.Session()
        retries = Retry(total=2, backoff_factor=1, status_forcelist=[429, 503])
        self.session.mount("https://", HTTPAdapter(max_retries=retries))
        self.session.headers.update({
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json, text/html, */*",
            "Accept-Language": "en-US,en;q=0.9",
        })
        self.rate_lo, self.rate_hi = rate_limit

    def polite_sleep(self):
        time.sleep(random.uniform(self.rate_lo, self.rate_hi))

    @abstractmethod
    def search(self, query: str, max_results: int = 20) -> SearchResults:
        """Execute a search query against this source."""
        ...

    @abstractmethod
    def can_handle(self, topic: str) -> bool:
        """Whether this source is relevant for a given topic."""
        ...

    def _make_result(self, **kwargs) -> SearchResult:
        kwargs.setdefault("source", self.name)
        return SearchResult(**kwargs)
