from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class DashboardAnalyticsModule(StaticEnterpriseModule):
    id = "dashboard_analytics"
    name = "Dashboard Analytics"
    description = "Builds KPIs, charts, trends, and usage metrics"
    category = "analytics"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=1800,
        confidence=0.9,
        risk_impact=0.0,
        evidence_prefix="dashboard",
        graph_type="Evidence",
        normalized_data={"kpis": [], "trends": [], "usage": []},
        raw_data={},
    )
