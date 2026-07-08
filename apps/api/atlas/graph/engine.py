from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from atlas.core.logging import logger


@dataclass(slots=True)
class GraphNode:
    node_type: str
    external_id: str
    properties: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class GraphEdge:
    edge_type: str
    source_id: str
    target_id: str
    confidence: float = 1.0
    properties: dict[str, Any] = field(default_factory=dict)


class GraphEngine:
    async def upsert_nodes(self, nodes: list[GraphNode]) -> None:
        logger.info("graph_nodes_upserted", node_count=len(nodes))

    async def upsert_edges(self, edges: list[GraphEdge]) -> None:
        logger.info("graph_edges_upserted", edge_count=len(edges))

    async def merge_duplicates(self) -> None:
        logger.info("graph_duplicates_merged")


graph_engine = GraphEngine()
