from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from atlas.core.logging import logger


@dataclass(slots=True)
class SearchResult:
    index: str
    hits: list[dict[str, Any]]


class SearchEngine:
    async def search(self, query: str, indexes: list[str] | None = None) -> SearchResult:
        logger.info("search_requested", query=query, indexes=indexes or [])
        return SearchResult(index=(indexes or ["default"])[0], hits=[])


search_engine = SearchEngine()
