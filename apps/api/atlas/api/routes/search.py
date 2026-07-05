from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/search", tags=["search"])


@router.get("")
async def search() -> dict[str, list[dict[str, str]]]:
    return {"data": []}
