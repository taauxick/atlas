from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class WAFDetectionModule(StaticWebsiteModule):
    id = "waf_detection"
    name = "WAF Detection"
    description = "Detects web application firewall presence and vendor"
    category = "security"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        confidence=0.68,
        risk_impact=0.07,
        evidence_prefix="waf",
        graph_type="Hosting",
        normalized_data={"waf": None, "vendor": None},
        raw_data={},
    )
