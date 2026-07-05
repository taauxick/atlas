from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/organizations", tags=["organizations"])


@router.get("")
async def list_organizations() -> dict[str, list[dict[str, str]]]:
    return {"data": []}
