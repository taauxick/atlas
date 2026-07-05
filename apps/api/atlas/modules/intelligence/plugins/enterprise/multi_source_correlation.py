from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class MultiSourceCorrelationModule(StaticEnterpriseModule):
    id = "multi_source_correlation"
    name = "Multi Source Correlation"
    description = "Merges evidence from multiple sources into confidence relationships"
    category = "correlation"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.74,
        risk_impact=0.16,
        evidence_prefix="correlation",
        graph_type="Evidence",
        normalized_data={"relationships": [], "confidence": 0.0, "timeline": []},
        raw_data={},
    )
