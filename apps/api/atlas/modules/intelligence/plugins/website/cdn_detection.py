from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class CDNDetectionModule(StaticWebsiteModule):
    id = "cdn_detection"
    name = "CDN Detection"
    description = "Detects CDN usage and origin hiding risk"
    category = "infrastructure"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        confidence=0.72,
        risk_impact=0.12,
        evidence_prefix="cdn",
        graph_type="Hosting",
        normalized_data={"cdn": None, "originHidden": None},
        raw_data={},
    )
