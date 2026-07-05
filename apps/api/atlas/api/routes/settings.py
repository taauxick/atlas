from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("")
async def settings_status() -> dict[str, str]:
    return {"status": "ready"}
