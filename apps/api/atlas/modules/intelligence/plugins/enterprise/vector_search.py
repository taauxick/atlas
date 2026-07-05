from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class VectorSearchModule(StaticEnterpriseModule):
    id = "vector_search"
    name = "Vector Search"
    description = "Stores embeddings and powers semantic search"
    category = "search"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.8,
        risk_impact=0.03,
        evidence_prefix="vector-search",
        graph_type="Evidence",
        normalized_data={"indexed": False, "collections": ["ai_embeddings"]},
        raw_data={},
    )
