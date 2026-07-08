from __future__ import annotations

from typing import Any
from urllib.parse import urlparse

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from atlas.core.config import get_settings
from atlas.core.exceptions import AtlasError
from atlas.core.logging import logger
from atlas.integrations.base import ProviderHealth


class WhoisFreaksError(AtlasError):
    code = "whoisfreaks_error"
    status_code = 502


class WhoisFreaksAdapter:
    """WhoisFreaks live APIs: WHOIS, DNS, SSL."""

    name = "whoisfreaks"
    base_url = "https://api.whoisfreaks.com"
    WHOIS_URL = "https://api.whoisfreaks.com/v2.0/whois/live"
    DNS_URL = "https://api.whoisfreaks.com/v1.0/dns/live"
    SSL_URL = "https://api.whoisfreaks.com/v1.0/ssl/live"

    def __init__(self) -> None:
        settings = get_settings()
        # User's second key first, then fallback
        self._api_keys = [
            key
            for key in (
                settings.whoisfreaks_api_key,
                settings.whoisfreaks_api_key_fallback,
            )
            if key
        ]

    async def authenticate(self) -> None:
        if not self._api_keys:
            raise WhoisFreaksError(
                "WhoisFreaks API key not configured",
                errors=[{"code": "missing_api_key", "message": "Set WHOISFREAKS_API_KEY"}],
            )

    async def health(self) -> ProviderHealth:
        if not self._api_keys:
            return ProviderHealth.DISABLED
        try:
            await self.lookup_whois("example.com")
            return ProviderHealth.HEALTHY
        except Exception:
            return ProviderHealth.UNHEALTHY

    @staticmethod
    def _extract_domain(target: str) -> str:
        if target.startswith("http"):
            return urlparse(target).hostname or target
        return target.replace("www.", "").split("/")[0]

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, max=10))
    async def lookup_whois(self, domain: str, **kwargs: Any) -> dict[str, Any]:
        domain = self._extract_domain(domain)
        payload = await self._request(
            self.WHOIS_URL,
            {"format": "json", "domainName": domain},
            require_status=True,
        )
        payload["_lookup_type"] = "whois"
        return payload

    async def lookup(self, domain: str, **kwargs: Any) -> dict[str, Any]:
        return await self.lookup_whois(domain, **kwargs)

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, max=10))
    async def lookup_dns(self, domain: str, record_type: str = "all") -> dict[str, Any]:
        domain = self._extract_domain(domain)
        payload = await self._request(
            self.DNS_URL,
            {"format": "json", "domainName": domain, "type": record_type},
            require_status=False,
        )
        payload["_lookup_type"] = "dns"
        payload["domain_name"] = domain
        return payload

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, max=10))
    async def lookup_ssl(self, domain: str) -> dict[str, Any]:
        domain = self._extract_domain(domain)
        payload = await self._request(
            self.SSL_URL,
            {"format": "json", "domainName": domain, "chain": "true"},
            require_status=False,
        )
        payload["_lookup_type"] = "ssl"
        payload["domain_name"] = domain
        return payload

    async def _request(
        self,
        url: str,
        params: dict[str, Any],
        *,
        require_status: bool,
    ) -> dict[str, Any]:
        await self.authenticate()
        last_error: Exception | None = None

        for api_key in self._api_keys:
            try:
                async with httpx.AsyncClient(timeout=httpx.Timeout(45.0)) as client:
                    response = await client.get(
                        url, params={**params, "apiKey": api_key}
                    )

                if response.status_code == 401:
                    logger.warning("whoisfreaks_key_rejected", suffix=api_key[-4:])
                    last_error = WhoisFreaksError(
                        "Invalid API key",
                        errors=[{"code": "invalid_api_key", "message": "API key rejected"}],
                    )
                    continue

                if response.status_code == 429:
                    raise WhoisFreaksError(
                        "Rate limit exceeded",
                        errors=[{"code": "rate_limit"}],
                    )

                if response.status_code >= 400:
                    raise WhoisFreaksError(
                        f"Request failed ({response.status_code})",
                        errors=[{"message": response.text[:300]}],
                    )

                payload = response.json()
                if require_status and not payload.get("status"):
                    raise WhoisFreaksError(
                        "Lookup unsuccessful",
                        errors=[{"message": str(payload.get("message", "failed"))}],
                    )
                return payload

            except WhoisFreaksError as exc:
                last_error = exc
                if exc.errors and any(
                    err.get("code") == "invalid_api_key" for err in exc.errors
                ):
                    continue
                raise

        raise WhoisFreaksError(
            "All WhoisFreaks API keys failed",
            errors=[{"message": str(last_error) if last_error else "Unknown error"}],
        )

    def normalize_whois(self, payload: dict[str, Any]) -> dict[str, Any]:
        from atlas.modules.collectors.plugins.whois.normalizer import normalize_whoisfreaks

        domain = payload.get("domain_name", "")
        return normalize_whoisfreaks(domain, payload)

    def normalize(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.normalize_whois(payload)

    def normalize_dns(self, payload: dict[str, Any]) -> dict[str, Any]:
        records = payload.get("dnsRecords") or []
        grouped: dict[str, list[Any]] = {}
        for record in records:
            rtype = record.get("dnsType") or record.get("type") or "UNKNOWN"
            grouped.setdefault(str(rtype), []).append(record)
        return {
            "domain": payload.get("domain_name"),
            "source": "whoisfreaks",
            "query_time": payload.get("queryTime"),
            "dns_types": payload.get("dnsTypes"),
            "record_groups": grouped,
            "records": records,
            "total_records": len(records),
        }

    def normalize_ssl(self, payload: dict[str, Any]) -> dict[str, Any]:
        certs = payload.get("sslCertificates") or payload.get("certificates") or []
        primary = certs[0] if certs else {}
        subject = primary.get("subject") or {}
        issuer = primary.get("issuer") or {}
        return {
            "domain": payload.get("domain_name"),
            "source": "whoisfreaks",
            "query_time": payload.get("queryTime"),
            "common_name": subject.get("commonName"),
            "issuer": issuer.get("commonName") or issuer.get("organization"),
            "valid_from": primary.get("validityStartDate"),
            "valid_to": primary.get("validityEndDate"),
            "signature_algorithm": primary.get("signatureAlgorithm"),
            "san_dns": (primary.get("extensions") or {}).get("subjectAlternativeNames", {}).get(
                "dnsNames", []
            ),
            "chain_length": len(certs),
            "certificates": certs,
        }

    def rate_limit(self) -> dict[str, Any]:
        return {"requests_per_minute": 60}

    def cache(self, key: str, payload: dict[str, Any], ttl: int) -> None:
        del key, payload, ttl


whoisfreaks_adapter = WhoisFreaksAdapter()
