from __future__ import annotations

from atlas.modules.intelligence.plugins.website._base import StaticModuleSpec, StaticWebsiteModule


class GeoLocationModule(StaticWebsiteModule):
    id = "geolocation"
    name = "Geolocation"
    description = "Maps IP or hosting location details"
    category = "infrastructure"
    provider = "IPinfo"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=43200,
        confidence=0.8,
        risk_impact=0.05,
        evidence_prefix="geo",
        graph_type="IP",
        normalized_data={"country": None, "region": None, "city": None, "latitude": None, "longitude": None, "timezone": None, "isp": None},
        raw_data={"provider": provider},
    )
