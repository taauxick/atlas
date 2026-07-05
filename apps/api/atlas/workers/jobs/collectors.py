from __future__ import annotations

from typing import Any

from atlas.core.logging import logger
from atlas.modules.collectors.base import CollectorContext, CollectorResult, TargetType
from atlas.modules.collectors.registry import collector_registry
from atlas.services.investigation_engine import investigation_engine


async def run_collector_job(
    collector_id: str,
    context: CollectorContext,
) -> CollectorResult:
    collector = collector_registry.get(collector_id)
    if collector is None:
        raise ValueError(f"Unknown collector: {collector_id}")

    logger.info(
        "collector_job_started",
        collector_id=collector_id,
        investigation_id=context.investigation_id,
    )
    return await collector.collect(context)


async def run_investigation_job(
    investigation_id: str,
    target: str,
    target_type: str,
    normalized_target: str,
    organization_id: str,
    case_id: str,
    collector_ids: list[str] | None = None,
) -> list[dict[str, Any]]:
    results = await investigation_engine.run_collectors(
        investigation_id=investigation_id,
        target=target,
        target_type=TargetType(target_type),
        normalized_target=normalized_target,
        organization_id=organization_id,
        case_id=case_id,
        collector_ids=collector_ids,
    )
    return results
