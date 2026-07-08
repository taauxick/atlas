from __future__ import annotations

from typing import Any
from urllib.parse import urlparse

from tenacity import retry, stop_after_attempt, wait_exponential

from atlas.core.cache import TTL_WHOIS, cache_service
from atlas.core.logging import logger
from atlas.integrations.whoisfreaks import WhoisFreaksError, whoisfreaks_adapter
from atlas.modules.collectors.base import (
    CollectorContext,
    CollectorResult,
    EvidenceType,
    TargetType,
)
from atlas.modules.collectors.plugin_utils import build_evidence
from atlas.modules.collectors.plugins.whois.config import WHOISCollectorConfig


class WHOISCollector:
    def __init__(self, manifest: dict[str, Any]) -> None:
        self.id = manifest["id"]
        self.name = manifest["name"]
        self.description = manifest["description"]
        self.category = manifest["category"]
        self.version = manifest["version"]
        self.target_types = [TargetType(t) for t in manifest["targetTypes"]]
        self.config = WHOISCollectorConfig(
            cache_ttl_seconds=manifest.get("cacheTtlSeconds", TTL_WHOIS)
        )
        self.adapter = whoisfreaks_adapter

    @retry(stop=stop_after_attempt(2), wait=wait_exponential(multiplier=1, max=8))
    async def collect(self, context: CollectorContext) -> CollectorResult:
        domain = context.normalized_target
        if context.target_type == TargetType.URL:
            domain = urlparse(domain).hostname or domain

        cache_key = f"whois:whoisfreaks:{domain}"
        cached = await cache_service.get(cache_key)
        if cached:
            return CollectorResult(
                collector_id=self.id,
                success=True,
                evidence=[
                    build_evidence(
                        evidence_type=EvidenceType.WHOIS,
                        source="whoisfreaks",
                        title=f"WHOIS for {domain}",
                        data=cached,
                    )
                ],
                metadata={"cached": True, "provider": "whoisfreaks"},
            )

        try:
            raw = await self.adapter.lookup(domain)
            data = self.adapter.normalize_whois(raw)
            await cache_service.set(cache_key, data, self.config.cache_ttl_seconds)

            return CollectorResult(
                collector_id=self.id,
                success=True,
                evidence=[
                    build_evidence(
                        evidence_type=EvidenceType.WHOIS,
                        source="whoisfreaks",
                        title=f"WHOIS for {domain}",
                        data=data,
                    )
                ],
                metadata={
                    "provider": "whoisfreaks",
                    "domain_registered": data.get("domain_registered"),
                    "query_time": data.get("query_time"),
                },
            )
        except WhoisFreaksError as exc:
            logger.error("whois_collector_failed", domain=domain, error=exc.message)
            return CollectorResult(
                collector_id=self.id,
                success=False,
                error=exc.message,
            )
        except Exception as exc:
            logger.error("whois_collector_unexpected", domain=domain, error=str(exc))
            return CollectorResult(
                collector_id=self.id,
                success=False,
                error=str(exc),
            )


def build_collector(manifest: dict[str, Any]) -> WHOISCollector:
    return WHOISCollector(manifest)
