from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from atlas.modules.intelligence.base import IntelligenceModule, ModuleContext, ModuleResult


@dataclass(slots=True)
class StaticModuleSpec:
    id: str
    name: str
    description: str
    category: str
    provider: str
    cache_ttl: int = 3600
    status: str = "success"
    confidence: float = 0.5
    risk_impact: float = 0.1
    evidence_prefix: str | None = None
    graph_type: str | None = None
    normalized_data: dict[str, Any] = field(default_factory=dict)
    raw_data: dict[str, Any] = field(default_factory=dict)


class StaticEnterpriseModule(IntelligenceModule):
    spec: StaticModuleSpec

    async def validate(self, context: ModuleContext) -> None:
        if not context.investigation_id:
            raise ValueError("Investigation ID is required")

    async def collect(self, context: ModuleContext) -> ModuleResult:
        evidence_id = (
            f"{self.spec.evidence_prefix or self.spec.id}:{context.investigation_id}"
        )
        graph_nodes: list[dict[str, Any]] = []
        if self.spec.graph_type:
            graph_nodes.append({"type": self.spec.graph_type, "id": context.investigation_id})

        return ModuleResult(
            status=self.spec.status,
            confidence=self.spec.confidence,
            source=self.spec.id,
            provider=self.spec.provider,
            cache_ttl=self.spec.cache_ttl,
            normalized_data=self.spec.normalized_data | {"investigationId": context.investigation_id},
            raw_data=self.spec.raw_data | {"caseId": context.case_id},
            risk_impact=self.spec.risk_impact,
            evidence_id=evidence_id,
            graph_nodes=graph_nodes,
        )

    async def normalize(self, result: ModuleResult) -> ModuleResult:
        return result

    async def correlate(self, result: ModuleResult) -> ModuleResult:
        return result

    async def calculateRisk(self, result: ModuleResult) -> ModuleResult:
        return result

    async def saveEvidence(self, result: ModuleResult) -> ModuleResult:
        return result

    async def cleanup(self, context: ModuleContext) -> None:
        return None

    async def healthCheck(self) -> dict[str, object]:
        return {"status": "healthy", "module": self.spec.id, "provider": self.spec.provider}
