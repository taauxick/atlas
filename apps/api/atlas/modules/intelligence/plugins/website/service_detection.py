from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class ServiceDetectionModule(StaticWebsiteModule):
    id = "service_detection"
    name = "Service Detection"
    description = "Identifies common services running on discovered hosts"
    category = "infrastructure"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        confidence=0.66,
        risk_impact=0.13,
        evidence_prefix="services",
        graph_type="IP",
        normalized_data={"services": []},
        raw_data={},
    )
