from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class WHOISCollectorConfig:
    cache_ttl_seconds: int = 86400
