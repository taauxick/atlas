from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import success_response
from atlas.services.store import store

router = APIRouter(prefix="/timeline", tags=["timeline"])


class TimelineExportRequest(BaseModel):
    format: str = "json"


@router.get("")
async def list_timeline(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    items: list[dict[str, Any]] = []
    for investigation in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0]:
        items.extend(await store.investigation_timeline(investigation["id"]))
    items.sort(key=lambda item: item.get("timestamp", ""))
    return success_response({"data": items})


@router.get("/{timeline_id}")
async def get_timeline(timeline_id: str) -> dict[str, Any]:
    investigation = await store.get_investigation(timeline_id)
    if not investigation:
        raise HTTPException(status_code=404, detail="Timeline not found")
    return success_response({"data": await store.investigation_timeline(timeline_id)})


@router.post("/export")
async def export_timeline(_: TimelineExportRequest) -> dict[str, Any]:
    return success_response({"jobId": "timeline_export_queued", "status": "queued"})
