from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import success_response
from atlas.services.store import store

router = APIRouter(prefix="/reports", tags=["reports"])


class ReportRequest(BaseModel):
    case_id: str | None = None
    investigation_id: str | None = None


@router.post("/pdf")
@router.post("/html")
@router.post("/json")
@router.post("/markdown")
async def create_report(_: ReportRequest) -> dict[str, Any]:
    return success_response({"jobId": "report_queued", "status": "queued"})


@router.get("")
async def list_reports(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    reports = [
        {
            "id": f"report_{investigation['id']}",
            "caseId": investigation["caseId"],
            "investigationId": investigation["id"],
            "title": investigation["target"],
        }
        for investigation in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0]
    ]
    return success_response({"data": reports})


@router.get("/{report_id}")
async def get_report(report_id: str) -> dict[str, Any]:
    return success_response({"id": report_id, "data": {}})


@router.delete("/{report_id}")
async def delete_report(report_id: str) -> dict[str, Any]:
    return success_response({"id": report_id, "deleted": True})
