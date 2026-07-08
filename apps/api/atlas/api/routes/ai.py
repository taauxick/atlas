from __future__ import annotations

from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from atlas.core.response import success_response

router = APIRouter(prefix="/ai", tags=["ai"])


class PromptRequest(BaseModel):
    target: str | None = None
    prompt: str | None = None


@router.post("/chat")
@router.post("/summary")
@router.post("/risk-analysis")
@router.post("/executive-summary")
@router.post("/recommendations")
@router.post("/explain")
async def ai_action(_: PromptRequest) -> dict[str, Any]:
    return success_response({"status": "queued"})


@router.get("")
async def ai_status() -> dict[str, str]:
    return success_response({"status": "ready"})
