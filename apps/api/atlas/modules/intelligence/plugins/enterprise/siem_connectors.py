from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class SIEMConnectorsModule(StaticEnterpriseModule):
    id = "siem_connectors"
    name = "SIEM Connectors"
    description = "Exports findings to SIEM platforms and security operations tools"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.88,
        risk_impact=0.01,
        evidence_prefix="siem",
        graph_type="Evidence",
        normalized_data={"connectors": ["Splunk", "Elastic", "Sentinel", "QRadar", "Chronicle"]},
        raw_data={},
    )
