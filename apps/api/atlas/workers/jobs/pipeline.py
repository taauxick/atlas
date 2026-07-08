from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from atlas.core.logging import logger


class PipelineStage(str, Enum):
    VALIDATE_TARGET = "validate_target"
    NORMALIZE_TARGET = "normalize_target"
    QUEUE_JOBS = "queue_jobs"
    RUN_COLLECTORS = "run_collectors"
    NORMALIZE_DATA = "normalize_data"
    CORRELATE = "correlate"
    BUILD_GRAPH = "build_graph"
    CALCULATE_RISK = "calculate_risk"
    BUILD_TIMELINE = "build_timeline"
    RUN_AI = "run_ai"
    STORE_RESULTS = "store_results"
    GENERATE_REPORT = "generate_report"
    NOTIFY_USER = "notify_user"


@dataclass(slots=True)
class PipelineEvent:
    stage: PipelineStage
    investigation_id: str
    status: str
    payload: dict[str, Any] = field(default_factory=dict)


class CollectorPipeline:
    async def emit(self, event: PipelineEvent) -> None:
        logger.info(
            "pipeline_event",
            stage=event.stage.value,
            investigation_id=event.investigation_id,
            status=event.status,
            **event.payload,
        )

    async def run(self, investigation_id: str, target: str) -> list[PipelineEvent]:
        events = [
            PipelineEvent(PipelineStage.VALIDATE_TARGET, investigation_id, "success", {"target": target}),
            PipelineEvent(PipelineStage.NORMALIZE_TARGET, investigation_id, "success"),
            PipelineEvent(PipelineStage.QUEUE_JOBS, investigation_id, "success"),
            PipelineEvent(PipelineStage.RUN_COLLECTORS, investigation_id, "queued"),
        ]
        for event in events:
            await self.emit(event)
        return events


collector_pipeline = CollectorPipeline()
