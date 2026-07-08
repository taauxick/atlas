from __future__ import annotations

import importlib
import json
from pathlib import Path
from typing import Any

from atlas.core.logging import logger
from atlas.modules.collectors.base import Collector, TargetType


class CollectorRegistry:
    """Discovers and registers manifest-based collector plugins."""

    def __init__(self) -> None:
        self._collectors: dict[str, Collector] = {}
        self._manifests: dict[str, dict[str, Any]] = {}

    def register(self, collector: Collector, manifest: dict[str, Any]) -> None:
        self._collectors[collector.id] = collector
        self._manifests[collector.id] = manifest
        logger.info(
            "collector_registered",
            collector_id=collector.id,
            name=manifest.get("name"),
            version=manifest.get("version"),
        )

    def get(self, collector_id: str) -> Collector | None:
        return self._collectors.get(collector_id)

    def list_all(self) -> list[dict[str, Any]]:
        return [
            {
                "id": collector_id,
                "name": manifest["name"],
                "description": manifest["description"],
                "category": manifest["category"],
                "version": manifest["version"],
                "targetTypes": manifest["targetTypes"],
                "enabled": manifest.get("enabled", True),
            }
            for collector_id, manifest in self._manifests.items()
        ]

    def get_for_target(self, target_type: TargetType) -> list[Collector]:
        return [
            collector
            for collector_id, collector in self._collectors.items()
            if target_type.value in self._manifests[collector_id]["targetTypes"]
        ]


def _load_plugins(registry: CollectorRegistry) -> None:
    plugins_dir = Path(__file__).parent / "plugins"
    if not plugins_dir.exists():
        return

    for plugin_path in sorted(plugins_dir.iterdir()):
        if not plugin_path.is_dir():
            continue

        manifest_path = plugin_path / "manifest.json"
        if not manifest_path.exists():
            logger.warning("collector_manifest_missing", plugin=plugin_path.name)
            continue

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("enabled") is False:
            continue
        module_name = f"atlas.modules.collectors.plugins.{plugin_path.name}.collector"
        module = importlib.import_module(module_name)
        collector = module.build_collector(manifest)
        registry.register(collector, manifest)


def create_registry() -> CollectorRegistry:
    registry = CollectorRegistry()
    _load_plugins(registry)
    return registry


collector_registry = create_registry()
