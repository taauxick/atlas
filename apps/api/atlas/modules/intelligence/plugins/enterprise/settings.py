from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class SettingsModule(StaticEnterpriseModule):
    id = "settings"
    name = "Settings"
    description = "Models appearance, security, notifications, API keys, and organizations settings"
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
        evidence_prefix="settings",
        graph_type="Organization",
        normalized_data={"appearance": True, "security": True, "notifications": True, "apiKeys": True},
        raw_data={},
    )
