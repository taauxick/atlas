from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/monitoring", tags=["monitoring"])


@router.get("")
async def list_monitors() -> dict[str, list[dict[str, str]]]:
    return {"data": []}
