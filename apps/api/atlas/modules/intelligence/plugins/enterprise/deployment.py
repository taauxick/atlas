from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class DeploymentModule(StaticEnterpriseModule):
    id = "deployment"
    name = "Deployment"
    description = "Models frontend, backend, database, graph, and Redis deployment targets"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.95,
        risk_impact=0.0,
        evidence_prefix="deployment",
        graph_type="Evidence",
        normalized_data={"frontend": "Vercel", "backend": "Railway", "database": "Supabase", "graph": "Neo4j Aura", "redis": "Upstash"},
        raw_data={},
    )
