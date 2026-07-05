import hashlib
import json
from datetime import datetime, timezone
from typing import Any

import dns.resolver
from tenacity import retry, stop_after_attempt, wait_exponential

from atlas.modules.collectors.base import (
    CollectorContext,
    CollectorResult,
    EvidenceItem,
    EvidenceType,
    TargetType,
)


class DNSCollector:
    id = "dns"
    name = "DNS Resolution"
    description = "Resolves A, AAAA, MX, NS, TXT, CNAME, SOA records"
    category = "infrastructure"
    version = "1.0.0"
    target_types = [TargetType.DOMAIN, TargetType.URL]

    RECORD_TYPES = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA", "CAA"]

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, max=10))
    async def collect(self, context: CollectorContext) -> CollectorResult:
        domain = context.normalized_target
        if context.target_type == TargetType.URL:
            from urllib.parse import urlparse

            domain = urlparse(domain).hostname or domain

        evidence: list[EvidenceItem] = []
        resolver = dns.resolver.Resolver()
        resolver.timeout = 5
        resolver.lifetime = 10

        for record_type in self.RECORD_TYPES:
            try:
                answers = resolver.resolve(domain, record_type)
                records = []
                for rdata in answers:
                    records.append(str(rdata))

                data = {
                    "domain": domain,
                    "record_type": record_type,
                    "records": records,
                    "ttl": answers.rrset.ttl if answers.rrset else None,
                }
                evidence.append(self._make_evidence(record_type, domain, data))
            except (
                dns.resolver.NoAnswer,
                dns.resolver.NXDOMAIN,
                dns.resolver.NoNameservers,
                dns.resolver.Timeout,
            ):
                continue
            except Exception:
                continue

        if not evidence:
            return CollectorResult(
                collector_id=self.id,
                success=False,
                error=f"No DNS records found for {domain}",
            )

        return CollectorResult(
            collector_id=self.id,
            success=True,
            evidence=evidence,
            metadata={"record_count": len(evidence)},
        )

    def _make_evidence(
        self, record_type: str, domain: str, data: dict[str, Any]
    ) -> EvidenceItem:
        payload = json.dumps(data, sort_keys=True, default=str)
        return EvidenceItem(
            type=EvidenceType.DNS_RECORD,
            source=self.id,
            title=f"{record_type} records for {domain}",
            data=data,
            sha256=hashlib.sha256(payload.encode()).hexdigest(),
            collected_at=datetime.now(timezone.utc),
        )
