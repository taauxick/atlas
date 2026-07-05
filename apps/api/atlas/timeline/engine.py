from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from atlas.core.logging import logger


@dataclass(slots=True)
class TimelineEvent:
    investigation_id: str
    event_type: str
    title: str
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    metadata: dict[str, Any] = field(default_factory=dict)


class TimelineEngine:
    async def record(self, event: TimelineEvent) -> None:
        logger.info(
            "timeline_event_recorded",
            investigation_id=event.investigation_id,
            event_type=event.event_type,
            title=event.title,
        )


timeline_engine = TimelineEngine()
