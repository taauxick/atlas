from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class APIHealthEngineModule(StaticEnterpriseModule):
    id = "api_health_engine"
    name = "API Health Engine"
    description = "Monitors provider availability and circuit breaker state"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=1800,
        confidence=0.85,
        risk_impact=0.01,
        evidence_prefix="health",
        graph_type="Evidence",
        normalized_data={"providers": [], "availability": [], "latency": []},
        raw_data={},
    )
