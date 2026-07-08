from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class BulkInvestigationModule(StaticEnterpriseModule):
    id = "bulk_investigation"
    name = "Bulk Investigation"
    description = "Queues and tracks bulk domain, URL, and IP investigations"
    category = "automation"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.66,
        risk_impact=0.08,
        evidence_prefix="bulk-investigation",
        graph_type="Evidence",
        normalized_data={"queued": 0, "failed": 0, "completed": 0},
        raw_data={},
    )
