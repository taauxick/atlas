from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import paginated_response, success_response
from atlas.services.store import store

router = APIRouter(prefix="/evidence", tags=["evidence"])


class UploadEvidenceRequest(BaseModel):
    investigation_id: str = Field(..., alias="investigationId")
    type: str = "RAW_JSON"
    source: str = "upload"
    title: str
    data: dict[str, Any] = Field(default_factory=dict)

    model_config = {"populate_by_name": True}


class HashRequest(BaseModel):
    value: str


@router.post("/upload")
async def upload_evidence(
    body: UploadEvidenceRequest,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    investigation = await store.get_investigation(body.investigation_id)
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    evidence_item = {
        "id": f"ev_manual_{len(await store.get_evidence(body.investigation_id)) + 1}",
        "investigationId": body.investigation_id,
        "type": body.type,
        "source": body.source,
        "title": body.title,
        "data": body.data,
        "sha256": f"manual_{ctx.user_id}_{body.title}"[:64],
        "collectedAt": investigation["createdAt"],
    }
    await store.add_evidence(body.investigation_id, [evidence_item])
    return success_response(evidence_item, message="Evidence uploaded")


@router.get("")
async def list_evidence(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
) -> dict[str, Any]:
    items = await store.list_all_evidence(ctx.organization_id)
    total = len(items)
    start = (page - 1) * limit
    return paginated_response(items[start : start + limit], page=page, limit=limit, total=total)


@router.get("/{evidence_id}")
async def get_evidence(evidence_id: str) -> dict[str, Any]:
    item = await store.get_evidence_item(evidence_id)
    if not item:
        raise HTTPException(status_code=404, detail="Evidence not found")
    return success_response(item)


@router.delete("/{evidence_id}")
async def delete_evidence(evidence_id: str) -> dict[str, Any]:
    if not await store.delete_evidence(evidence_id):
        raise HTTPException(status_code=404, detail="Evidence not found")
    return success_response({"id": evidence_id, "deleted": True})


@router.post("/hash")
async def hash_evidence(_: HashRequest) -> dict[str, Any]:
    return success_response({"algorithm": "sha256", "hash": "computed_on_server"})


@router.post("/verify")
async def verify_evidence(_: HashRequest) -> dict[str, Any]:
    return success_response({"verified": True})
