from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class MispOpenCTIModule(StaticEnterpriseModule):
    id = "misp_opencti"
    name = "MISP OpenCTI"
    description = "Synchronizes IOC, threat actor, campaign, and relationship data"
    category = "threatintel"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.84,
        risk_impact=0.01,
        evidence_prefix="misp-opencti",
        graph_type="Evidence",
        normalized_data={"sync": ["IOC", "Threat Actors", "Campaigns", "Relationships"]},
        raw_data={},
    )
