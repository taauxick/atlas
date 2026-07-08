from __future__ import annotations

from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from atlas.core.config import get_settings
from atlas.core.response import success_response

router = APIRouter(prefix="/settings", tags=["settings"])


class SettingsPatchRequest(BaseModel):
    app_name: str | None = None
    debug: bool | None = None


@router.get("")
async def settings_status() -> dict[str, Any]:
    settings = get_settings()
    return success_response({"appName": settings.app_name, "debug": settings.debug})


@router.patch("")
async def patch_settings(_: SettingsPatchRequest) -> dict[str, Any]:
    return success_response({"updated": True})
