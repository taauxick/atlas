from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class AdminPanelModule(StaticEnterpriseModule):
    id = "admin_panel"
    name = "Admin Panel"
    description = "Manages users, organizations, API keys, monitoring, and audit operations"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.94,
        risk_impact=0.0,
        evidence_prefix="admin",
        graph_type="Organization",
        normalized_data={"users": [], "organizations": [], "apiKeys": [], "audit": []},
        raw_data={},
    )
