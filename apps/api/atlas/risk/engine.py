from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from atlas.core.logging import logger


@dataclass(slots=True)
class RiskAssessment:
    score: float
    confidence: float
    reasons: list[str] = field(default_factory=list)
    recommendations: list[str] = field(default_factory=list)


class RiskEngine:
    async def assess(self, signals: list[dict[str, Any]]) -> RiskAssessment:
        score = 0.0
        reasons: list[str] = []
        if signals:
            score = min(100.0, len(signals) * 5.0)
            reasons.append("Collected signals indicate active infrastructure and surface area.")
        logger.info("risk_assessed", score=score, signal_count=len(signals))
        return RiskAssessment(
            score=score,
            confidence=min(1.0, len(signals) / 10.0 if signals else 0.0),
            reasons=reasons,
            recommendations=["Review high-confidence matches", "Generate executive summary"],
        )


risk_engine = RiskEngine()
