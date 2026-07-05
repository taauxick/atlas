from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from atlas.core.logging import logger


@dataclass(slots=True)
class NotificationPayload:
    user_id: str
    title: str
    body: str
    metadata: dict[str, Any]


class NotificationEngine:
    async def send(self, payload: NotificationPayload) -> None:
        logger.info("notification_sent", user_id=payload.user_id, title=payload.title)


notification_engine = NotificationEngine()
