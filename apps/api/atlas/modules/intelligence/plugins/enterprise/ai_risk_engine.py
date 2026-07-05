from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class AIRiskEngineModule(StaticEnterpriseModule):
    id = "ai_risk_engine"
    name = "AI Risk Engine"
    description = "Combines threat intel, exposure, infrastructure, monitoring, and CVEs into a risk narrative"
    category = "ai"
    provider = "OpenAI"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.9,
        risk_impact=0.03,
        evidence_prefix="ai-risk",
        graph_type="Evidence",
        normalized_data={"risk": None, "confidence": None, "recommendations": []},
        raw_data={"inputs": ["Threat Intel", "Exposure", "Infrastructure", "Monitoring", "CVEs"]},
    )
