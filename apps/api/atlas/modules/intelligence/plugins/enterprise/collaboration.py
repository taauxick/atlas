from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class CollaborationModule(StaticEnterpriseModule):
    id = "collaboration"
    name = "Collaboration"
    description = "Tracks comments, mentions, assignments, activity feed, and live presence"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=1800,
        confidence=0.88,
        risk_impact=0.01,
        evidence_prefix="collaboration",
        graph_type="Evidence",
        normalized_data={"comments": [], "mentions": [], "assignments": [], "presence": []},
        raw_data={},
    )
