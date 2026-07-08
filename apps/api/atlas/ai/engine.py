from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from atlas.core.logging import logger


@dataclass(slots=True)
class AIResponse:
    content: str
    metadata: dict[str, Any]


class AIEngine:
    async def complete(self, prompt: str, context: dict[str, Any] | None = None) -> AIResponse:
        logger.info("ai_request", prompt_length=len(prompt))
        return AIResponse(content="AI analysis placeholder", metadata=context or {})


ai_engine = AIEngine()
