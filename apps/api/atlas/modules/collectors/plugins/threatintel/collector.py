from __future__ import annotations

from typing import Any
from urllib.parse import urlparse

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from atlas.core.config import get_settings
from atlas.modules.collectors.base import (
    CollectorContext,
    CollectorResult,
    EvidenceType,
    TargetType,
)
from atlas.modules.collectors.plugin_utils import build_evidence
from atlas.modules.collectors.plugins.threatintel.config import (
    ThreatIntelCollectorConfig,
)


class ThreatIntelCollector:
    def __init__(self, manifest: dict[str, Any]) -> None:
        self.id = manifest["id"]
        self.name = manifest["name"]
        self.description = manifest["description"]
        self.category = manifest["category"]
        self.version = manifest["version"]
        self.target_types = [TargetType(t) for t in manifest["targetTypes"]]
        self.config = ThreatIntelCollectorConfig()
        self.settings = get_settings()

    @retry(stop=stop_after_attempt(2), wait=wait_exponential(multiplier=1, max=8))
    async def collect(self, context: CollectorContext) -> CollectorResult:
        providers = await self._query_providers(context)
        evidence = []
        for provider in providers:
            if provider.get("matches"):
                evidence.append(
                    build_evidence(
                        evidence_type=EvidenceType.THREAT_INTEL,
                        source=self.id,
                        title=f"Threat intel matches from {provider['provider']}",
                        data=provider,
                    )
                )

        if not evidence:
            return CollectorResult(
                collector_id=self.id,
                success=False,
                error="No configured threat intel providers returned matches",
                metadata={"providers_checked": len(providers)},
            )

        return CollectorResult(
            collector_id=self.id,
            success=True,
            evidence=evidence,
            metadata={"providers_checked": len(providers)},
        )

    async def _query_providers(self, context: CollectorContext) -> list[dict[str, Any]]:
        providers: list[dict[str, Any]] = []
        target = context.normalized_target
        lookup_target = self._target_for_provider(context)

        async with httpx.AsyncClient(timeout=self.config.request_timeout_seconds) as client:
            if self.settings.virustotal_api_key:
                providers.append(await self._query_virustotal(client, lookup_target))
            if self.settings.securitytrails_api_key and context.target_type in {TargetType.DOMAIN, TargetType.URL}:
                providers.append(await self._query_securitytrails(client, lookup_target))

        return providers

    def _target_for_provider(self, context: CollectorContext) -> str:
        if context.target_type == TargetType.URL:
            hostname = urlparse(context.normalized_target).hostname
            return hostname or context.normalized_target
        return context.normalized_target

    async def _query_virustotal(self, client: httpx.AsyncClient, target: str) -> dict[str, Any]:
        response = await client.get(
            "https://www.virustotal.com/api/v3/domains/" + target,
            headers={"x-apikey": self.settings.virustotal_api_key},
        )
        if response.status_code != 200:
            return {"provider": "virustotal", "target": target, "matches": [], "status": response.status_code}
        payload = response.json()
        return {
            "provider": "virustotal",
            "target": target,
            "matches": payload.get("data", {}).get("attributes", {}).get("last_analysis_stats", {}),
        }

    async def _query_securitytrails(self, client: httpx.AsyncClient, target: str) -> dict[str, Any]:
        response = await client.get(
            f"https://api.securitytrails.com/v1/domain/{target}",
            headers={"APIKEY": self.settings.securitytrails_api_key},
        )
        if response.status_code != 200:
            return {"provider": "securitytrails", "target": target, "matches": [], "status": response.status_code}
        payload = response.json()
        return {
            "provider": "securitytrails",
            "target": target,
            "matches": {
                "current_dns": payload.get("current_dns", []),
                "tags": payload.get("tags", []),
                "record_count": payload.get("record_count"),
            },
        }


def build_collector(manifest: dict[str, Any]) -> ThreatIntelCollector:
    return ThreatIntelCollector(manifest)
