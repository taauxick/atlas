from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class DocumentationModule(StaticEnterpriseModule):
    id = "documentation"
    name = "Documentation"
    description = "Maintains Swagger, OpenAPI, README, and architecture docs"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.96,
        risk_impact=0.0,
        evidence_prefix="docs",
        graph_type="Evidence",
        normalized_data={"swagger": True, "openapi": True, "readme": True, "architecture": True},
        raw_data={},
    )
