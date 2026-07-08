from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import success_response
from atlas.services.store import store

router = APIRouter(prefix="/monitoring", tags=["monitoring"])


class MonitorRequest(BaseModel):
    target: str


@router.post("")
async def create_monitor(_: MonitorRequest) -> dict[str, Any]:
    return success_response({"id": "monitor_queued", "status": "active"})


@router.get("")
async def list_monitors(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    monitors = [
        {
            "id": investigation["id"],
            "target": investigation["target"],
            "status": investigation["status"],
        }
        for investigation in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0]
    ]
    return success_response({"data": monitors})


@router.patch("/{monitor_id}")
async def patch_monitor(monitor_id: str) -> dict[str, Any]:
    return success_response({"id": monitor_id, "updated": True})


@router.delete("/{monitor_id}")
async def delete_monitor(monitor_id: str) -> dict[str, Any]:
    return success_response({"id": monitor_id, "deleted": True})


@router.post("/{monitor_id}/pause")
async def pause_monitor(monitor_id: str) -> dict[str, Any]:
    return success_response({"id": monitor_id, "status": "paused"})


@router.post("/{monitor_id}/resume")
async def resume_monitor(monitor_id: str) -> dict[str, Any]:
    return success_response({"id": monitor_id, "status": "running"})
