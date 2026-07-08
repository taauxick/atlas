from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class STIXTaxiiModule(StaticEnterpriseModule):
    id = "stix_taxii"
    name = "STIX TAXII"
    description = "Exports and imports threat intelligence in STIX/TAXII form"
    category = "threatintel"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.86,
        risk_impact=0.01,
        evidence_prefix="stix-taxii",
        graph_type="Evidence",
        normalized_data={"formats": ["STIX", "TAXII"]},
        raw_data={},
    )
