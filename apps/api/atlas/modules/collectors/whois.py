import whois

from atlas.modules.collectors.base import (
    CollectorContext,
    CollectorResult,
    EvidenceItem,
    EvidenceType,
    TargetType,
)


class WHOISCollector:
    id = "whois"
    name = "WHOIS Lookup"
    description = "Retrieves domain registration and ownership information"
    category = "infrastructure"
    version = "1.0.0"
    target_types = [TargetType.DOMAIN, TargetType.URL]

    async def collect(self, context: CollectorContext) -> CollectorResult:
        domain = context.normalized_target
        if context.target_type == TargetType.URL:
            from urllib.parse import urlparse

            domain = urlparse(domain).hostname or domain

        try:
            w = whois.whois(domain)
            data = {
                "domain": domain,
                "registrar": w.registrar,
                "creation_date": str(w.creation_date) if w.creation_date else None,
                "expiration_date": str(w.expiration_date)
                if w.expiration_date
                else None,
                "updated_date": str(w.updated_date) if w.updated_date else None,
                "name_servers": w.name_servers,
                "status": w.status,
                "emails": w.emails,
                "org": w.org,
                "country": w.country,
            }

            import hashlib
            import json
            from datetime import datetime, timezone

            payload = json.dumps(data, sort_keys=True, default=str)
            evidence = EvidenceItem(
                type=EvidenceType.WHOIS,
                source=self.id,
                title=f"WHOIS for {domain}",
                data=data,
                sha256=hashlib.sha256(payload.encode()).hexdigest(),
                collected_at=datetime.now(timezone.utc),
            )

            return CollectorResult(
                collector_id=self.id,
                success=True,
                evidence=[evidence],
            )
        except Exception as exc:
            return CollectorResult(
                collector_id=self.id,
                success=False,
                error=str(exc),
            )
