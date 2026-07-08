from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class BackupEngineModule(StaticEnterpriseModule):
    id = "backup_engine"
    name = "Backup Engine"
    description = "Coordinates database, evidence, storage, and PITR backups"
    category = "platform"
    provider = "internal"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.95,
        risk_impact=0.0,
        evidence_prefix="backup",
        graph_type="Evidence",
        normalized_data={"database": True, "evidence": True, "storage": True, "pitr": True},
        raw_data={},
    )
