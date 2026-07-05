from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class ProjectDiscoveryPipelineModule(StaticEnterpriseModule):
    id = "projectdiscovery_pipeline"
    name = "ProjectDiscovery Pipeline"
    description = "Runs subfinder, dnsx, httpx, katana, naabu, and nuclei in sequence"
    category = "automation"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.77,
        risk_impact=0.2,
        evidence_prefix="projectdiscovery",
        graph_type="Evidence",
        normalized_data={"workflow": ["subfinder", "dnsx", "httpx", "katana", "naabu", "nuclei"], "summary": None},
        raw_data={},
    )
