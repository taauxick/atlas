from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class HostingProviderModule(StaticWebsiteModule):
    id = "hosting_provider"
    name = "Hosting Provider"
    description = "Detects cloud and hosting provider metadata"
    category = "infrastructure"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        confidence=0.6,
        risk_impact=0.08,
        evidence_prefix="hosting",
        graph_type="Hosting",
        normalized_data={"cloudProvider": None, "hostingProvider": None, "virtualization": None, "shared": None},
        raw_data={},
    )
