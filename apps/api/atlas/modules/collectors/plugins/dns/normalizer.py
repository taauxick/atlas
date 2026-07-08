from __future__ import annotations

from typing import Any


def normalize_dns_records(
    *,
    domain: str,
    record_type: str,
    records: list[str],
    ttl: int | None,
) -> dict[str, Any]:
    return {
        "domain": domain,
        "record_type": record_type,
        "records": records,
        "ttl": ttl,
    }
