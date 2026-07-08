from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from typing import Any

from atlas.modules.collectors.base import EvidenceItem, EvidenceType


def hash_evidence(data: dict[str, Any]) -> str:
    payload = json.dumps(data, sort_keys=True, default=str)
    return hashlib.sha256(payload.encode()).hexdigest()


def build_evidence(
    *,
    evidence_type: EvidenceType,
    source: str,
    title: str,
    data: dict[str, Any],
) -> EvidenceItem:
    return EvidenceItem(
        type=evidence_type,
        source=source,
        title=title,
        data=data,
        sha256=hash_evidence(data),
        collected_at=datetime.now(timezone.utc),
    )
