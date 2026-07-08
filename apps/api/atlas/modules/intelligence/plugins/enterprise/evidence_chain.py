from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class EvidenceChainModule(StaticEnterpriseModule):
    id = "evidence_chain"
    name = "Evidence Chain"
    description = "Maintains immutable evidence history and chain of custody"
    category = "evidence"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.95,
        risk_impact=0.0,
        evidence_prefix="evidence-chain",
        graph_type="Evidence",
        normalized_data={"hashes": [], "versions": [], "custody": []},
        raw_data={},
    )
