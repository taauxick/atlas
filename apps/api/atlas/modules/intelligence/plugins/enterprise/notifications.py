from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class NotificationsModule(StaticEnterpriseModule):
    id = "notifications"
    name = "Notifications"
    description = "Routes email, Slack, Discord, Telegram, webhook, and realtime notifications"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=1800,
        confidence=0.92,
        risk_impact=0.01,
        evidence_prefix="notifications",
        graph_type="Evidence",
        normalized_data={"channels": ["email", "slack", "discord", "telegram", "webhook", "realtime"]},
        raw_data={},
    )
