from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from atlas.core.logging import logger
from atlas.modules.collectors.base import TargetType
from atlas.graph.engine import GraphEdge, GraphNode, graph_engine
from atlas.modules.intelligence.base import ModuleContext, ModuleResult
from atlas.modules.intelligence.registry import module_registry
from atlas.modules.intelligence.target import TargetNormalizer
from atlas.notifications.engine import NotificationPayload, notification_engine
from atlas.risk.engine import risk_engine
from atlas.services.store import store
from atlas.timeline.engine import TimelineEvent, timeline_engine


@dataclass(slots=True)
class ModuleExecutionSummary:
    investigation_id: str
    results: list[ModuleResult] = field(default_factory=list)
    normalized_target: dict[str, Any] = field(default_factory=dict)


class IntelligencePipeline:
    async def run(self, context: ModuleContext) -> ModuleExecutionSummary:
        target_module = module_registry.get(TargetNormalizer.id)
        if target_module is None:
            raise RuntimeError("Target normalizer is unavailable")

        normalized_target = await target_module.run(context)
        normalized_payload = normalized_target.normalized_data

        results: list[ModuleResult] = [normalized_target]
        ordered_module_ids = [
            "whois",
            "rdap",
            "dns",
            "ssl",
            "headers",
            "security_headers",
            "cookies",
            "reverse_ip",
            "reverse_whois",
            "asn_lookup",
            "reverse_asn",
            "geolocation",
            "hosting_provider",
            "cdn_detection",
            "waf_detection",
            "origin_ip_discovery",
            "port_discovery",
            "service_detection",
            "banner_grabbing",
            "ai_copilot",
            "multi_source_correlation",
            "threat_enrichment",
            "threat_actor_attribution",
            "projectdiscovery_pipeline",
            "bulk_investigation",
            "api_quota_manager",
            "api_health_engine",
            "vector_search",
            "global_search",
            "ai_risk_engine",
            "executive_reports",
            "timeline_engine",
            "evidence_chain",
            "dashboard_analytics",
            "live_monitoring",
            "observability",
            "performance_engine",
            "security_engine",
        ]

        for module_id in ordered_module_ids:
            module = module_registry.get(module_id)
            if module is None:
                continue
            result = await module.run(
                ModuleContext(
                    investigation_id=context.investigation_id,
                    target=context.target,
                    target_type=context.target_type,
                    normalized_target=normalized_payload.get("canonical", context.normalized_target),
                    organization_id=context.organization_id,
                    case_id=context.case_id,
                    metadata={"parentModule": TargetNormalizer.id},
                )
            )
            results.append(result)

        logger.info(
            "intelligence_pipeline_completed",
            investigation_id=context.investigation_id,
            module_count=len(results),
        )

        for result in results:
            if result.evidence_id:
                await store.add_evidence(
                    context.investigation_id,
                    [
                        {
                            "id": result.evidence_id,
                            "investigationId": context.investigation_id,
                            "type": result.source.upper(),
                            "source": result.source,
                            "title": result.source,
                            "data": result.normalized_data,
                            "sha256": result.evidence_id,
                            "collectedAt": result.timestamp.isoformat(),
                        }
                    ],
                )

            if result.graph_nodes:
                await graph_engine.upsert_nodes(
                    [
                        GraphNode(
                            node_type=node.get("type", result.source),
                            external_id=str(node.get("id", result.evidence_id)),
                            properties=node.get("properties", {}),
                        )
                        for node in result.graph_nodes
                    ]
                )

            await timeline_engine.record(
                TimelineEvent(
                    investigation_id=context.investigation_id,
                    event_type=result.source,
                    title=f"{result.source} completed",
                    metadata={"status": result.status, "provider": result.provider},
                )
            )

        risk_assessment = await risk_engine.assess(
            [
                {
                    "source": result.source,
                    "status": result.status,
                    "riskImpact": result.risk_impact,
                    "normalizedData": result.normalized_data,
                }
                for result in results
            ]
        )

        if risk_assessment.score >= 50:
            await notification_engine.send(
                NotificationPayload(
                    user_id=context.organization_id,
                    title="Investigation risk elevated",
                    body=f"Investigation {context.investigation_id} reached risk score {risk_assessment.score}.",
                    metadata={"investigationId": context.investigation_id},
                )
            )

        return ModuleExecutionSummary(
            investigation_id=context.investigation_id,
            results=results,
            normalized_target=normalized_payload,
        )


intelligence_pipeline = IntelligencePipeline()
