from typing import Any

from atlas.core.logging import logger
from atlas.modules.collectors.base import Collector, CollectorContext, TargetType
from atlas.modules.collectors.dns import DNSCollector
from atlas.modules.collectors.http import HTTPCollector
from atlas.modules.collectors.whois import WHOISCollector


class CollectorRegistry:
    """Plugin registry for OSINT collectors."""

    def __init__(self) -> None:
        self._collectors: dict[str, Collector] = {}

    def register(self, collector: Collector) -> None:
        self._collectors[collector.id] = collector
        logger.info(
            "collector_registered",
            collector_id=collector.id,
            name=collector.name,
        )

    def get(self, collector_id: str) -> Collector | None:
        return self._collectors.get(collector_id)

    def list_all(self) -> list[dict[str, Any]]:
        return [
            {
                "id": c.id,
                "name": c.name,
                "description": c.description,
                "category": c.category,
                "version": c.version,
                "targetTypes": [t.value for t in c.target_types],
                "enabled": True,
            }
            for c in self._collectors.values()
        ]

    def get_for_target(self, target_type: TargetType) -> list[Collector]:
        return [c for c in self._collectors.values() if target_type in c.target_types]


def create_registry() -> CollectorRegistry:
    registry = CollectorRegistry()
    registry.register(DNSCollector())
    registry.register(HTTPCollector())
    registry.register(WHOISCollector())
    return registry


collector_registry = create_registry()
