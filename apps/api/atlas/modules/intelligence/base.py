from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from atlas.modules.collectors.base import TargetType


@dataclass(slots=True)
class ModuleResult:
    status: str
    confidence: float
    source: str
    provider: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    cache_ttl: int = 300
    normalized_data: dict[str, Any] = field(default_factory=dict)
    raw_data: dict[str, Any] = field(default_factory=dict)
    risk_impact: float = 0.0
    evidence_id: str = field(default_factory=lambda: f"ev_{uuid4().hex[:16]}")
    graph_nodes: list[dict[str, Any]] = field(default_factory=list)


@dataclass(slots=True)
class ModuleContext:
    investigation_id: str
    target: str
    target_type: TargetType
    normalized_target: str
    organization_id: str
    case_id: str
    metadata: dict[str, Any] = field(default_factory=dict)


class IntelligenceModule(ABC):
    id: str
    name: str
    description: str
    category: str
    provider: str
    cache_ttl: int = 300

    def __init__(self) -> None:
        self._health_status = "healthy"

    @abstractmethod
    async def validate(self, context: ModuleContext) -> None: ...

    @abstractmethod
    async def collect(self, context: ModuleContext) -> ModuleResult: ...

    @abstractmethod
    async def normalize(self, result: ModuleResult) -> ModuleResult: ...

    @abstractmethod
    async def correlate(self, result: ModuleResult) -> ModuleResult: ...

    @abstractmethod
    async def calculateRisk(self, result: ModuleResult) -> ModuleResult: ...

    @abstractmethod
    async def saveEvidence(self, result: ModuleResult) -> ModuleResult: ...

    @abstractmethod
    async def cleanup(self, context: ModuleContext) -> None: ...

    @abstractmethod
    async def healthCheck(self) -> dict[str, Any]: ...

    async def run(self, context: ModuleContext) -> ModuleResult:
        await self.validate(context)
        result = await self.collect(context)
        result = await self.normalize(result)
        result = await self.correlate(result)
        result = await self.calculateRisk(result)
        result = await self.saveEvidence(result)
        await self.cleanup(context)
        return result
