import asyncio
from typing import Any

from atlas.core.logging import logger
from atlas.modules.collectors.base import CollectorContext, TargetType
from atlas.modules.collectors.registry import collector_registry


class InvestigationEngine:
    """Orchestrates collector execution and correlation."""

    async def run_collectors(
        self,
        investigation_id: str,
        target: str,
        target_type: TargetType,
        normalized_target: str,
        organization_id: str,
        case_id: str,
        collector_ids: list[str] | None = None,
    ) -> list[dict[str, Any]]:
        context = CollectorContext(
            investigation_id=investigation_id,
            target=target,
            target_type=target_type,
            normalized_target=normalized_target,
            organization_id=organization_id,
            case_id=case_id,
        )

        if collector_ids:
            collectors = [
                c
                for cid in collector_ids
                if (c := collector_registry.get(cid)) is not None
            ]
        else:
            collectors = collector_registry.get_for_target(target_type)

        logger.info(
            "investigation_started",
            investigation_id=investigation_id,
            target=normalized_target,
            collector_count=len(collectors),
        )

        tasks = [collector.collect(context) for collector in collectors]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        output: list[dict[str, Any]] = []
        for result in results:
            if isinstance(result, Exception):
                logger.error("collector_exception", error=str(result))
                continue
            output.append(
                {
                    "collector_id": result.collector_id,
                    "success": result.success,
                    "error": result.error,
                    "evidence_count": len(result.evidence),
                    "evidence": [
                        {
                            "type": e.type.value,
                            "source": e.source,
                            "title": e.title,
                            "data": e.data,
                            "sha256": e.sha256,
                            "collected_at": e.collected_at.isoformat(),
                        }
                        for e in result.evidence
                    ],
                    "metadata": result.metadata,
                }
            )

        return output

    def calculate_risk(self, evidence_results: list[dict[str, Any]]) -> tuple[str, float]:
        score = 0.0

        for result in evidence_results:
            if not result.get("success"):
                continue
            for item in result.get("evidence", []):
                data = item.get("data", {})
                if item.get("type") == "HTTP_RESPONSE":
                    headers = data.get("security_headers", {})
                    if not headers.get("strict-transport-security"):
                        score += 5
                    if not headers.get("content-security-policy"):
                        score += 3
                    if data.get("status_code", 200) >= 400:
                        score += 2

        if score >= 20:
            return "CRITICAL", min(score, 100)
        if score >= 10:
            return "HIGH", score
        if score >= 5:
            return "MEDIUM", score
        if score > 0:
            return "LOW", score
        return "INFO", 0.0


investigation_engine = InvestigationEngine()
