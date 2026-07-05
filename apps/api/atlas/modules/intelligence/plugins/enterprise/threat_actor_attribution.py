from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class ThreatActorAttributionModule(StaticEnterpriseModule):
    id = "threat_actor_attribution"
    name = "Threat Actor Attribution"
    description = "Correlates campaigns, threat groups, malware families, and ATT&CK techniques"
    category = "threatintel"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        confidence=0.58,
        risk_impact=0.18,
        evidence_prefix="actor-attribution",
        graph_type="Evidence",
        normalized_data={"campaigns": [], "threatGroups": [], "malwareFamilies": [], "attackTactics": []},
        raw_data={},
    )
