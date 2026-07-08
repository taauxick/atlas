from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class LiveMonitoringModule(StaticEnterpriseModule):
    id = "live_monitoring"
    name = "Live Monitoring"
    description = "Tracks realtime progress, logs, collector and worker status"
    category = "monitoring"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=900,
        confidence=0.95,
        risk_impact=0.0,
        evidence_prefix="live-monitoring",
        graph_type="Evidence",
        normalized_data={"logs": [], "collectorStatus": [], "workerStatus": []},
        raw_data={},
    )
