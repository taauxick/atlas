from __future__ import annotations

from typing import Any
from urllib.parse import urlparse

from atlas.core.cache import TTL_CERTIFICATE, cache_service
from atlas.core.logging import logger
from atlas.integrations.whoisfreaks import WhoisFreaksError, whoisfreaks_adapter
from atlas.modules.collectors.base import (
    CollectorContext,
    CollectorResult,
    EvidenceType,
    TargetType,
)
from atlas.modules.collectors.plugin_utils import build_evidence


class SSLCollector:
    def __init__(self, manifest: dict[str, Any]) -> None:
        self.id = manifest["id"]
        self.name = manifest["name"]
        self.description = manifest["description"]
        self.category = manifest["category"]
        self.version = manifest["version"]
        self.target_types = [TargetType(t) for t in manifest["targetTypes"]]
        self.adapter = whoisfreaks_adapter

    async def collect(self, context: CollectorContext) -> CollectorResult:
        domain = context.normalized_target
        if context.target_type == TargetType.URL:
            domain = urlparse(domain).hostname or domain

        cache_key = f"ssl:whoisfreaks:{domain}"
        cached = await cache_service.get(cache_key)
        if cached:
            return CollectorResult(
                collector_id=self.id,
                success=True,
                evidence=[
                    build_evidence(
                        evidence_type=EvidenceType.SSL_CERT,
                        source="whoisfreaks",
                        title=f"SSL certificate for {domain}",
                        data=cached,
                    )
                ],
                metadata={"cached": True},
            )

        try:
            raw = await self.adapter.lookup_ssl(domain)
            data = self.adapter.normalize_ssl(raw)
            await cache_service.set(cache_key, data, TTL_CERTIFICATE)

            return CollectorResult(
                collector_id=self.id,
                success=True,
                evidence=[
                    build_evidence(
                        evidence_type=EvidenceType.SSL_CERT,
                        source="whoisfreaks",
                        title=f"SSL certificate for {domain}",
                        data=data,
                    )
                ],
                metadata={"provider": "whoisfreaks", "chain_length": data.get("chain_length", 0)},
            )
        except WhoisFreaksError as exc:
            logger.error("ssl_collector_failed", domain=domain, error=exc.message)
            return CollectorResult(collector_id=self.id, success=False, error=exc.message)
        except Exception as exc:
            return CollectorResult(collector_id=self.id, success=False, error=str(exc))


def build_collector(manifest: dict[str, Any]) -> SSLCollector:
    return SSLCollector(manifest)
