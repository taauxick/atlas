from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class OriginIPDiscoveryModule(StaticWebsiteModule):
    id = "origin_ip_discovery"
    name = "Origin IP Discovery"
    description = "Attempts to infer origin IPs from historical and passive sources"
    category = "infrastructure"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=43200,
        confidence=0.52,
        risk_impact=0.2,
        evidence_prefix="origin-ip",
        graph_type="IP",
        normalized_data={"originIps": [], "sources": []},
        raw_data={},
    )
