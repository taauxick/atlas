from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/ai", tags=["ai"])


@router.get("")
async def ai_status() -> dict[str, str]:
    return {"status": "ready"}
