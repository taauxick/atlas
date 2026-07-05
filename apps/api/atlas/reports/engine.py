from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from atlas.core.logging import logger


@dataclass(slots=True)
class ReportArtifact:
    format: str
    content: dict[str, Any]


class ReportEngine:
    async def render(self, investigation_id: str, format: str = "json") -> ReportArtifact:
        logger.info("report_render_requested", investigation_id=investigation_id, format=format)
        return ReportArtifact(format=format, content={"investigationId": investigation_id, "format": format})


report_engine = ReportEngine()
