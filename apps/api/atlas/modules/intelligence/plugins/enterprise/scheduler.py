from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class SchedulerModule(StaticEnterpriseModule):
    id = "scheduler"
    name = "Scheduler"
    description = "Runs hourly, daily, weekly, monthly, and cron-based jobs"
    category = "automation"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.62,
        risk_impact=0.03,
        evidence_prefix="scheduler",
        graph_type="Evidence",
        normalized_data={"schedules": [], "nextRun": None},
        raw_data={},
    )
