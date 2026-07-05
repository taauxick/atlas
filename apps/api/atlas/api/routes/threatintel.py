from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/threatintel", tags=["threatintel"])


@router.get("")
async def list_threat_intel() -> dict[str, list[dict[str, str]]]:
    return {"data": []}
