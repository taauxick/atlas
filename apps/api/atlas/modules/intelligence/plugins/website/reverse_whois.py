from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class ReverseWHOISModule(StaticWebsiteModule):
    id = "reverse_whois"
    name = "Reverse WHOIS"
    description = "Links related domains by registrant, email, phone, and organization"
    category = "domain"
    provider = "WhoisXML"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=43200,
        confidence=0.62,
        risk_impact=0.12,
        evidence_prefix="reverse-whois",
        graph_type="Organization",
        normalized_data={"relatedDomains": [], "registrant": None, "emails": [], "phones": []},
        raw_data={"fallbacks": ["RDAP", "SecurityTrails"]},
    )
