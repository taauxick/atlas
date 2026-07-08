from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class CICDModule(StaticEnterpriseModule):
    id = "cicd"
    name = "CI CD"
    description = "Models deployment pipelines for frontend, backend, database, graph, and Redis"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.94,
        risk_impact=0.0,
        evidence_prefix="cicd",
        graph_type="Evidence",
        normalized_data={"pipelines": ["frontend", "backend", "database", "graph", "redis"]},
        raw_data={},
    )
