from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class APIQuotaManagerModule(StaticEnterpriseModule):
    id = "api_quota_manager"
    name = "API Quota Manager"
    description = "Tracks quotas, credits, and provider fallback state"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=1800,
        confidence=0.85,
        risk_impact=0.01,
        evidence_prefix="quota",
        graph_type="Evidence",
        normalized_data={"providers": [], "priority": [], "fallbacks": []},
        raw_data={},
    )
