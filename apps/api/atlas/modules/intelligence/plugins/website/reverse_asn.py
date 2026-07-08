from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class ReverseASNModule(StaticWebsiteModule):
    id = "reverse_asn"
    name = "Reverse ASN"
    description = "Finds owned prefixes, IP ranges, and related domains for an ASN"
    category = "infrastructure"
    provider = "IPinfo"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=43200,
        confidence=0.55,
        risk_impact=0.1,
        evidence_prefix="reverse-asn",
        graph_type="ASN",
        normalized_data={"ownedPrefixes": [], "ipRanges": [], "organizations": [], "relatedDomains": []},
        raw_data={"provider": provider},
    )
