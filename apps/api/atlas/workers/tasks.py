import asyncio
from typing import Any

from atlas.core.logging import logger
from atlas.modules.collectors.base import CollectorContext
from atlas.modules.collectors.base import TargetType
from atlas.services.investigation_engine import investigation_engine
from atlas.modules.intelligence.base import ModuleContext
from atlas.modules.intelligence.services.pipeline import intelligence_pipeline
from atlas.workers.jobs.collectors import run_collector_job
from atlas.workers.jobs.pipeline import collector_pipeline
from atlas.workers.celery_app import celery_app


@celery_app.task(
    name="atlas.workers.tasks.run_collector",
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 3},
)
def run_collector(
    self,
    collector_id: str,
    context_data: dict[str, Any],
) -> dict[str, Any]:
    context = CollectorContext(**context_data)
    result = asyncio.run(run_collector_job(collector_id, context))
    return {
        "collector_id": result.collector_id,
        "success": result.success,
        "error": result.error,
        "evidence_count": len(result.evidence),
        "metadata": result.metadata,
    }


@celery_app.task(name="atlas.workers.tasks.run_investigation", bind=True)
def run_investigation(
    self,
    investigation_id: str,
    target: str,
    target_type: str,
    normalized_target: str,
    organization_id: str,
    case_id: str,
) -> dict:
    logger.info(
        "celery_investigation_start",
        investigation_id=investigation_id,
        task_id=self.request.id,
    )

    async def _run() -> list[dict[str, Any]]:
        await collector_pipeline.run(investigation_id, target)
        await intelligence_pipeline.run(
            ModuleContext(
                investigation_id=investigation_id,
                target=target,
                target_type=TargetType(target_type),
                normalized_target=normalized_target,
                organization_id=organization_id,
                case_id=case_id,
            )
        )
        return await investigation_engine.run_collectors(
            investigation_id=investigation_id,
            target=target,
            target_type=TargetType(target_type),
            normalized_target=normalized_target,
            organization_id=organization_id,
            case_id=case_id,
        )

    results = asyncio.run(_run())

    risk_level, risk_score = investigation_engine.calculate_risk(results)

    return {
        "investigation_id": investigation_id,
        "results": results,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "evidence_count": sum(r.get("evidence_count", 0) for r in results),
    }
