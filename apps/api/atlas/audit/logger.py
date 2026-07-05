from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from atlas.core.logging import logger


@dataclass(slots=True)
class AuditEvent:
    action: str
    actor_id: str
    organization_id: str
    metadata: dict[str, Any]


class AuditLogger:
    async def record(self, event: AuditEvent) -> None:
        logger.info(
            "audit_event_recorded",
            action=event.action,
            actor_id=event.actor_id,
            organization_id=event.organization_id,
        )


audit_logger = AuditLogger()
