from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DNSCollectorConfig:
    record_types: tuple[str, ...] = (
        "A",
        "AAAA",
        "MX",
        "NS",
        "TXT",
        "CNAME",
        "SOA",
        "CAA",
    )
    resolver_timeout: int = 5
    resolver_lifetime: int = 10
    retry_attempts: int = 3
