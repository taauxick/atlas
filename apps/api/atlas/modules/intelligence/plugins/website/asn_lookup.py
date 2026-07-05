from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class ASNLookupModule(StaticWebsiteModule):
    id = "asn_lookup"
    name = "ASN Lookup"
    description = "Resolves ASN ownership, prefixes, peers, and country"
    category = "infrastructure"
    provider = "IPinfo"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=43200,
        confidence=0.66,
        risk_impact=0.08,
        evidence_prefix="asn",
        graph_type="ASN",
        normalized_data={"asn": None, "organization": None, "prefixes": [], "peers": [], "country": None},
        raw_data={"providers": ["IPinfo", "RIPE", "Team Cymru"]},
    )
