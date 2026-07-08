from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class AuditCenterModule(StaticEnterpriseModule):
    id = "audit_center"
    name = "Audit Center"
    description = "Records every user action, API call, export, and login"
    category = "platform"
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
        evidence_prefix="audit",
        graph_type="Evidence",
        normalized_data={"actions": [], "apiCalls": [], "exports": [], "logins": []},
        raw_data={},
    )
