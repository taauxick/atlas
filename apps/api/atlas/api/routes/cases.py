from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import paginated_response, success_response
from atlas.services.store import store

router = APIRouter(prefix="/cases", tags=["cases"])


class CreateCaseRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=5000)
    priority: str = "MEDIUM"
    tags: list[str] = Field(default_factory=list)
    is_private: bool = Field(False, alias="isPrivate")

    model_config = {"populate_by_name": True}


class PatchCaseRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: str | None = None
    tags: list[str] | None = None
    is_private: bool | None = Field(None, alias="isPrivate")

    model_config = {"populate_by_name": True}

@router.get("")
async def list_cases(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
) -> dict[str, Any]:
    items, total = await store.list_cases(ctx.organization_id, page, limit)
    return paginated_response(items, page=page, limit=limit, total=total)


@router.post("", status_code=201)
async def create_case(
    body: CreateCaseRequest,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    case = await store.create_case(
        organization_id=ctx.organization_id,
        user_id=ctx.user_id,
        title=body.title,
        description=body.description,
        priority=body.priority,
        tags=body.tags,
        is_private=body.is_private,
    )
    return success_response(case, message="Case created")


@router.get("/{case_id}")
async def get_case(case_id: str) -> dict[str, Any]:
    case = await store.get_case(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    return success_response(case)


@router.patch("/{case_id}")
async def patch_case(case_id: str, body: PatchCaseRequest) -> dict[str, Any]:
    updated = await store.update_case(case_id, **body.model_dump(exclude_none=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Case not found")
    return success_response(updated)


@router.delete("/{case_id}")
async def delete_case(case_id: str) -> dict[str, Any]:
    if not await store.delete_case(case_id):
        raise HTTPException(status_code=404, detail="Case not found")
    return success_response({"id": case_id, "deleted": True})


@router.post("/{case_id}/archive")
async def archive_case(case_id: str) -> dict[str, Any]:
    updated = await store.update_case(case_id, status="ARCHIVED")
    if not updated:
        raise HTTPException(status_code=404, detail="Case not found")
    return success_response(updated, message="Case archived")


@router.post("/{case_id}/restore")
async def restore_case(case_id: str) -> dict[str, Any]:
    updated = await store.update_case(case_id, status="OPEN")
    if not updated:
        raise HTTPException(status_code=404, detail="Case not found")
    return success_response(updated, message="Case restored")


@router.post("/{case_id}/duplicate")
async def duplicate_case(
    case_id: str,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    duplicated = await store.duplicate_case(case_id, ctx.user_id)
    if not duplicated:
        raise HTTPException(status_code=404, detail="Case not found")
    return success_response(duplicated, message="Case duplicated")


@router.get("/{case_id}/timeline")
async def case_timeline(case_id: str) -> dict[str, Any]:
    case = await store.get_case(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    timeline = [
        {
            "id": investigation["id"],
            "type": "investigation",
            "timestamp": investigation["createdAt"],
            "title": investigation["target"],
        }
        for investigation in await store.list_case_investigations(case_id)
    ]
    return success_response({"data": timeline})


@router.get("/{case_id}/evidence")
async def case_evidence(case_id: str) -> dict[str, Any]:
    case = await store.get_case(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    evidence = []
    for investigation in await store.list_case_investigations(case_id):
        evidence.extend(await store.get_evidence(investigation["id"]))
    return success_response({"data": evidence})


@router.get("/{case_id}/reports")
async def case_reports(case_id: str) -> dict[str, Any]:
    case = await store.get_case(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    reports = [
        {
            "id": f"report_{case_id}",
            "caseId": case_id,
            "format": "json",
            "title": case["title"],
        }
    ]
    return success_response({"data": reports})
