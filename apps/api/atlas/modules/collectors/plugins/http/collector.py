from __future__ import annotations

import asyncio
import socket
import ssl
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlparse

import httpx
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.serialization import Encoding
from tenacity import retry, stop_after_attempt, wait_exponential

from atlas.modules.collectors.base import (
    CollectorContext,
    CollectorResult,
    EvidenceType,
    TargetType,
)
from atlas.modules.collectors.plugin_utils import build_evidence
from atlas.modules.collectors.plugins.http.config import HTTPCollectorConfig
from atlas.modules.collectors.plugins.http.normalizer import normalize_http_response


class HTTPCollector:
    def __init__(self, manifest: dict[str, Any]) -> None:
        self.id = manifest["id"]
        self.name = manifest["name"]
        self.description = manifest["description"]
        self.category = manifest["category"]
        self.version = manifest["version"]
        self.target_types = [TargetType(t) for t in manifest["targetTypes"]]
        self.config = HTTPCollectorConfig()

    @retry(
        stop=stop_after_attempt(2),
        wait=wait_exponential(multiplier=1, max=8),
    )
    async def collect(self, context: CollectorContext) -> CollectorResult:
        url = self._build_url(context)
        evidence = []
        certificate_evidence = await self._collect_certificate(url)

        async with httpx.AsyncClient(
            follow_redirects=True,
            timeout=httpx.Timeout(self.config.timeout_seconds),
            verify=True,
        ) as client:
            try:
                response = await client.get(url)
                headers = dict(response.headers)
                data = normalize_http_response(
                    url=str(response.url),
                    status_code=response.status_code,
                    headers=headers,
                    security_header_keys=self.config.security_headers,
                    redirect_chain=[str(r.url) for r in response.history],
                    content_length=len(response.content),
                    tls_certificate=certificate_evidence.data if certificate_evidence else None,
                )
                evidence.append(
                    build_evidence(
                        evidence_type=EvidenceType.HTTP_RESPONSE,
                        source=self.id,
                        title=f"HTTP response for {url}",
                        data=data,
                    )
                )

                ip_evidence = self._resolve_ip(context.normalized_target)
                if ip_evidence:
                    evidence.append(ip_evidence)
                if certificate_evidence:
                    evidence.append(certificate_evidence)
            except httpx.HTTPError as exc:
                return CollectorResult(
                    collector_id=self.id,
                    success=False,
                    error=str(exc),
                )

        return CollectorResult(collector_id=self.id, success=True, evidence=evidence)

    def _build_url(self, context: CollectorContext) -> str:
        if context.target_type == TargetType.URL:
            return context.normalized_target
        return f"https://{context.normalized_target}"

    def _resolve_ip(self, target: str):
        hostname = urlparse(target).hostname if target.startswith("http") else target
        try:
            results = socket.getaddrinfo(hostname, None)
            ips = list({r[4][0] for r in results})
            return build_evidence(
                evidence_type=EvidenceType.IP_RESOLUTION,
                source=self.id,
                title=f"IP resolution for {hostname}",
                data={"hostname": hostname, "addresses": ips},
            )
        except socket.gaierror:
            return None

    async def _collect_certificate(self, url: str):
        parsed = urlparse(url)
        hostname = parsed.hostname
        if not hostname:
            return None

        port = parsed.port or (443 if parsed.scheme == "https" else 80)
        if parsed.scheme != "https" and port != 443:
            return None

        try:
            context = ssl.create_default_context()
            _, writer = await asyncio.wait_for(
                asyncio.open_connection(
                    hostname,
                    443,
                    ssl=context,
                    server_hostname=hostname,
                ),
                timeout=self.config.timeout_seconds,
            )
            ssl_object = writer.get_extra_info("ssl_object")
            if ssl_object is None:
                writer.close()
                return None

            cert_der = ssl_object.getpeercert(binary_form=True)
            writer.close()
            if hasattr(writer, "wait_closed"):
                await writer.wait_closed()

            if not cert_der:
                return None

            certificate = x509.load_der_x509_certificate(cert_der)
            subject = certificate.subject.rfc4514_string()
            issuer = certificate.issuer.rfc4514_string()
            san_extension = None
            try:
                san_extension = certificate.extensions.get_extension_for_class(
                    x509.SubjectAlternativeName
                ).value
            except x509.ExtensionNotFound:
                san_extension = None

            san_names = []
            if san_extension is not None:
                san_names = [name.value for name in san_extension if hasattr(name, "value")]

            fingerprint = certificate.fingerprint(hashes.SHA256()).hex()
            not_before = certificate.not_valid_before.replace(tzinfo=timezone.utc)
            not_after = certificate.not_valid_after.replace(tzinfo=timezone.utc)
            days_until_expiry = (not_after - datetime.now(timezone.utc)).days

            return build_evidence(
                evidence_type=EvidenceType.SSL_CERT,
                source=self.id,
                title=f"TLS certificate for {hostname}",
                data={
                    "hostname": hostname,
                    "subject": subject,
                    "issuer": issuer,
                    "serial_number": format(certificate.serial_number, "x"),
                    "fingerprint_sha256": fingerprint,
                    "not_before": not_before.isoformat(),
                    "not_after": not_after.isoformat(),
                    "days_until_expiry": days_until_expiry,
                    "subject_alt_names": san_names,
                    "signature_algorithm": certificate.signature_hash_algorithm.name if certificate.signature_hash_algorithm else None,
                    "pem": certificate.public_bytes(Encoding.PEM).decode(),
                },
            )
        except Exception:
            return None


def build_collector(manifest: dict[str, Any]) -> HTTPCollector:
    return HTTPCollector(manifest)
