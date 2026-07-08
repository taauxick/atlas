from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class ExecutiveReportsModule(StaticEnterpriseModule):
    id = "executive_reports"
    name = "Executive Reports"
    description = "Generates SOC, management, legal, incident, and OSINT reports"
    category = "reports"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.86,
        risk_impact=0.01,
        evidence_prefix="reports",
        graph_type="Evidence",
        normalized_data={"formats": ["PDF", "HTML", "Markdown", "JSON", "STIX"]},
        raw_data={},
    )
