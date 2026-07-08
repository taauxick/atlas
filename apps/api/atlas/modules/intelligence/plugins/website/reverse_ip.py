from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class ReverseIPModule(StaticWebsiteModule):
    id = "reverse_ip"
    name = "Reverse IP Lookup"
    description = "Discovers domains sharing an IP or hosting footprint"
    category = "infrastructure"
    provider = "SecurityTrails"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        status="success",
        confidence=0.58,
        risk_impact=0.18,
        evidence_prefix="reverse-ip",
        graph_type="IP",
        normalized_data={"hostedDomains": [], "neighbors": [], "sharedHosting": []},
        raw_data={"providers": ["SecurityTrails", "ViewDNS", "WhoisXML", "Censys"]},
    )
