from __future__ import annotations

from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from atlas.core.response import success_response

router = APIRouter(prefix="/notifications", tags=["notifications"])


class NotificationReadRequest(BaseModel):
    ids: list[str] = []


@router.get("")
async def list_notifications() -> dict[str, Any]:
    return success_response({"data": []})


@router.patch("/read")
async def mark_notifications_read(_: NotificationReadRequest) -> dict[str, Any]:
    return success_response({"updated": True})


@router.delete("/{notification_id}")
async def delete_notification(notification_id: str) -> dict[str, Any]:
    return success_response({"id": notification_id, "deleted": True})
