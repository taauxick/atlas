from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class ThreatEnrichmentModule(StaticEnterpriseModule):
    id = "threat_enrichment"
    name = "Automatic Threat Enrichment"
    description = "Enriches domains, IPs, URLs, certificates, emails, and hashes"
    category = "threatintel"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=21600,
        confidence=0.7,
        risk_impact=0.22,
        evidence_prefix="threat-enrichment",
        graph_type="Evidence",
        normalized_data={"enrichments": [], "providers": ["VirusTotal", "OTX", "ThreatFox", "AbuseIPDB", "OpenCTI"]},
        raw_data={},
    )
