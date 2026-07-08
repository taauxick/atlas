from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class PlaybookEngineModule(StaticEnterpriseModule):
    id = "playbook_engine"
    name = "Playbook Engine"
    description = "Executes reusable investigation playbooks"
    category = "automation"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.7,
        risk_impact=0.05,
        evidence_prefix="playbook",
        graph_type="Evidence",
        normalized_data={"playbooks": ["Quick Scan", "Full Scan", "Threat Intel", "Infrastructure"]},
        raw_data={},
    )
