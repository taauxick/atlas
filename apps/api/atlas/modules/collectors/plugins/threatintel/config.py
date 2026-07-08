from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ThreatIntelCollectorConfig:
    request_timeout_seconds: float = 15.0
    max_results: int = 20
