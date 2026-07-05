from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class BannerGrabbingModule(StaticWebsiteModule):
    id = "banner_grabbing"
    name = "Banner Grabbing"
    description = "Collects banners and basic version fingerprints"
    category = "infrastructure"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        confidence=0.63,
        risk_impact=0.08,
        evidence_prefix="banner",
        graph_type="Hosting",
        normalized_data={"banner": None, "software": None, "os": None},
        raw_data={},
    )
