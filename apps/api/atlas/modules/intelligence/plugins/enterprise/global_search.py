from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class GlobalSearchModule(StaticEnterpriseModule):
    id = "global_search"
    name = "Global Search"
    description = "Searches cases, evidence, domains, URLs, IPs, reports, and users"
    category = "search"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=1800,
        confidence=0.78,
        risk_impact=0.02,
        evidence_prefix="global-search",
        graph_type="Evidence",
        normalized_data={"indexes": ["cases", "evidence", "domains", "urls", "ips", "reports", "certificates", "users"]},
        raw_data={},
    )
