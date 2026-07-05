import hashlib
import json
import socket
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlparse

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from atlas.modules.collectors.base import (
    CollectorContext,
    CollectorResult,
    EvidenceItem,
    EvidenceType,
    TargetType,
)


class HTTPCollector:
    id = "http"
    name = "HTTP Analysis"
    description = "Fetches HTTP headers, status, redirects, and security headers"
    category = "web"
    version = "1.0.0"
    target_types = [TargetType.DOMAIN, TargetType.URL, TargetType.IP]

    SECURITY_HEADERS = [
        "strict-transport-security",
        "content-security-policy",
        "x-frame-options",
        "x-content-type-options",
        "referrer-policy",
        "permissions-policy",
        "cross-origin-opener-policy",
        "cross-origin-resource-policy",
    ]

    @retry(stop=stop_after_attempt(2), wait=wait_exponential(multiplier=1, max=8))
    async def collect(self, context: CollectorContext) -> CollectorResult:
        url = self._build_url(context)
        evidence: list[EvidenceItem] = []

        async with httpx.AsyncClient(
            follow_redirects=True,
            timeout=httpx.Timeout(15.0),
            verify=True,
        ) as client:
            try:
                response = await client.get(url)
                headers = dict(response.headers)
                security_headers = {
                    h: headers.get(h) for h in self.SECURITY_HEADERS if h in headers
                }

                data: dict[str, Any] = {
                    "url": str(response.url),
                    "status_code": response.status_code,
                    "headers": headers,
                    "security_headers": security_headers,
                    "redirect_chain": [str(r.url) for r in response.history],
                    "content_length": len(response.content),
                    "content_type": headers.get("content-type"),
                    "server": headers.get("server"),
                }

                evidence.append(
                    EvidenceItem(
                        type=EvidenceType.HTTP_RESPONSE,
                        source=self.id,
                        title=f"HTTP response for {url}",
                        data=data,
                        sha256=hashlib.sha256(
                            json.dumps(data, sort_keys=True, default=str).encode()
                        ).hexdigest(),
                        collected_at=datetime.now(timezone.utc),
                    )
                )

                ip_data = await self._resolve_ip(context.normalized_target)
                if ip_data:
                    evidence.append(ip_data)

            except httpx.HTTPError as exc:
                return CollectorResult(
                    collector_id=self.id,
                    success=False,
                    error=str(exc),
                )

        return CollectorResult(
            collector_id=self.id,
            success=True,
            evidence=evidence,
        )

    def _build_url(self, context: CollectorContext) -> str:
        if context.target_type == TargetType.URL:
            return context.normalized_target
        target = context.normalized_target
        return f"https://{target}"

    async def _resolve_ip(self, target: str) -> EvidenceItem | None:
        hostname = target
        if target.startswith("http"):
            hostname = urlparse(target).hostname or target

        try:
            results = socket.getaddrinfo(hostname, None)
            ips = list({r[4][0] for r in results})
            data = {"hostname": hostname, "addresses": ips}
            return EvidenceItem(
                type=EvidenceType.IP_RESOLUTION,
                source=self.id,
                title=f"IP resolution for {hostname}",
                data=data,
                sha256=hashlib.sha256(
                    json.dumps(data, sort_keys=True).encode()
                ).hexdigest(),
                collected_at=datetime.now(timezone.utc),
            )
        except socket.gaierror:
            return None
