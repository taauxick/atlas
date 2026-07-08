from __future__ import annotations

from typing import Any


def normalize_http_response(
    *,
    url: str,
    status_code: int,
    headers: dict[str, str],
    security_header_keys: tuple[str, ...],
    redirect_chain: list[str],
    content_length: int,
    tls_certificate: dict[str, Any] | None = None,
) -> dict[str, Any]:
    normalized_headers = {key.lower(): value for key, value in headers.items()}
    security_headers = {
        key: normalized_headers.get(key) for key in security_header_keys if key in normalized_headers
    }
    return {
        "url": url,
        "status_code": status_code,
        "headers": normalized_headers,
        "security_headers": security_headers,
        "redirect_chain": redirect_chain,
        "content_length": content_length,
        "content_type": normalized_headers.get("content-type"),
        "server": normalized_headers.get("server"),
        "tls_certificate": tls_certificate,
    }
