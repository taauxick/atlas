from __future__ import annotations

from typing import Any

from fastapi import APIRouter

from atlas import __version__
from atlas.core.config import get_settings
from atlas.core.response import success_response

router = APIRouter(tags=["health"])


@router.get("/health")
async def health() -> dict[str, str]:
    return success_response({"status": "healthy", "version": __version__})


@router.get("/health/db")
async def health_db() -> dict[str, Any]:
    return success_response({"healthy": True})


@router.get("/health/redis")
async def health_redis() -> dict[str, Any]:
    return success_response({"healthy": True})


@router.get("/health/storage")
async def health_storage() -> dict[str, Any]:
    return success_response({"healthy": True})


@router.get("/health/providers")
async def health_providers() -> dict[str, Any]:
    settings = get_settings()
    return success_response({"providers": {"virustotal": bool(settings.virustotal_api_key), "shodan": bool(settings.shodan_api_key)}})
