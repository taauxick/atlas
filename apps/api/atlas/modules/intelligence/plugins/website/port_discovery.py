from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class PortDiscoveryModule(StaticWebsiteModule):
    id = "port_discovery"
    name = "Port Discovery"
    description = "Identifies open, filtered, and closed ports"
    category = "infrastructure"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        confidence=0.7,
        risk_impact=0.16,
        evidence_prefix="ports",
        graph_type="IP",
        normalized_data={"openPorts": [], "filteredPorts": [], "closedPorts": []},
        raw_data={},
    )
