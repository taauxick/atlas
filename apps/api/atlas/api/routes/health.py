from __future__ import annotations

from fastapi import APIRouter

from atlas import __version__

router = APIRouter(tags=["health"])


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "healthy", "version": __version__}
