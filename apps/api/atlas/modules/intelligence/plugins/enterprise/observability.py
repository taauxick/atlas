from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class ObservabilityModule(StaticEnterpriseModule):
    id = "observability"
    name = "Observability"
    description = "Tracks metrics, traces, and health checks for the platform"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=1800,
        confidence=0.95,
        risk_impact=0.0,
        evidence_prefix="observability",
        graph_type="Evidence",
        normalized_data={"metrics": [], "traces": [], "health": []},
        raw_data={},
    )
