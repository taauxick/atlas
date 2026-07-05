from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("")
async def admin_status() -> dict[str, str]:
    return {"status": "ready"}
