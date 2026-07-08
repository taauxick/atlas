from __future__ import annotations

from typing import Any
from urllib.parse import urlparse

from atlas.core.cache import TTL_DNS, cache_service
from atlas.core.logging import logger
from atlas.integrations.whoisfreaks import WhoisFreaksError, whoisfreaks_adapter
from atlas.modules.collectors.base import (
    CollectorContext,
    CollectorResult,
    EvidenceType,
    TargetType,
)
from atlas.modules.collectors.plugin_utils import build_evidence
from atlas.modules.collectors.plugins.dns.config import DNSCollectorConfig


class DNSCollector:
    def __init__(self, manifest: dict[str, Any]) -> None:
        self.id = manifest["id"]
        self.name = manifest["name"]
        self.description = manifest["description"]
        self.category = manifest["category"]
        self.version = manifest["version"]
        self.target_types = [TargetType(t) for t in manifest["targetTypes"]]
        self.config = DNSCollectorConfig()
        self.adapter = whoisfreaks_adapter

    async def collect(self, context: CollectorContext) -> CollectorResult:
        domain = context.normalized_target
        if context.target_type == TargetType.URL:
            domain = urlparse(domain).hostname or domain

        cache_key = f"dns:whoisfreaks:{domain}"
        cached = await cache_service.get(cache_key)
        if cached:
            return CollectorResult(
                collector_id=self.id,
                success=True,
                evidence=[
                    build_evidence(
                        evidence_type=EvidenceType.DNS_RECORD,
                        source="whoisfreaks",
                        title=f"DNS records for {domain}",
                        data=cached,
                    )
                ],
                metadata={"cached": True, "provider": "whoisfreaks"},
            )

        try:
            raw = await self.adapter.lookup_dns(domain, record_type="all")
            data = self.adapter.normalize_dns(raw)
            await cache_service.set(cache_key, data, TTL_DNS)

            if not data.get("records"):
                return CollectorResult(
                    collector_id=self.id,
                    success=False,
                    error=f"No DNS records found for {domain}",
                )

            return CollectorResult(
                collector_id=self.id,
                success=True,
                evidence=[
                    build_evidence(
                        evidence_type=EvidenceType.DNS_RECORD,
                        source="whoisfreaks",
                        title=f"DNS records for {domain} ({data['total_records']} records)",
                        data=data,
                    )
                ],
                metadata={"provider": "whoisfreaks", "record_count": data["total_records"]},
            )
        except WhoisFreaksError as exc:
            logger.error("dns_collector_failed", domain=domain, error=exc.message)
            return CollectorResult(collector_id=self.id, success=False, error=exc.message)
        except Exception as exc:
            return CollectorResult(collector_id=self.id, success=False, error=str(exc))


def build_collector(manifest: dict[str, Any]) -> DNSCollector:
    return DNSCollector(manifest)
