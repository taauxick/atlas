from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Protocol


class TargetType(str, Enum):
    DOMAIN = "DOMAIN"
    URL = "URL"
    IP = "IP"
    EMAIL = "EMAIL"
    HASH = "HASH"
    ASN = "ASN"
    CIDR = "CIDR"


class EvidenceType(str, Enum):
    DNS_RECORD = "DNS_RECORD"
    WHOIS = "WHOIS"
    SSL_CERT = "SSL_CERT"
    HTTP_RESPONSE = "HTTP_RESPONSE"
    SCREENSHOT = "SCREENSHOT"
    SUBDOMAIN = "SUBDOMAIN"
    IP_RESOLUTION = "IP_RESOLUTION"
    TECHNOLOGY = "TECHNOLOGY"
    THREAT_INTEL = "THREAT_INTEL"
    VULNERABILITY = "VULNERABILITY"
    PORT_SCAN = "PORT_SCAN"
    BANNER = "BANNER"
    RAW_JSON = "RAW_JSON"
    RAW_TEXT = "RAW_TEXT"
    OTHER = "OTHER"


@dataclass(frozen=True)
class CollectorContext:
    investigation_id: str
    target: str
    target_type: TargetType
    normalized_target: str
    organization_id: str
    case_id: str


@dataclass
class EvidenceItem:
    type: EvidenceType
    source: str
    title: str
    data: dict[str, Any]
    sha256: str
    collected_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


@dataclass
class CollectorResult:
    collector_id: str
    success: bool
    evidence: list[EvidenceItem] = field(default_factory=list)
    error: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


class Collector(Protocol):
    id: str
    name: str
    description: str
    category: str
    version: str
    target_types: list[TargetType]

    async def collect(self, context: CollectorContext) -> CollectorResult: ...
