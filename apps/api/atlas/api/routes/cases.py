from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.services.store import store

router = APIRouter(prefix="/cases", tags=["cases"])


class CreateCaseRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=5000)
    priority: str = "MEDIUM"
    tags: list[str] = Field(default_factory=list)
    is_private: bool = Field(False, alias="isPrivate")

    model_config = {"populate_by_name": True}

@router.get("")
async def list_cases(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
) -> dict[str, Any]:
    items, total = store.list_cases(ctx.organization_id, page, limit)
    return {
        "data": items,
        "meta": {
            "page": page,
            "limit": limit,
            "total": total,
            "totalPages": max(1, (total + limit - 1) // limit),
        },
    }


@router.post("", status_code=201)
async def create_case(
    body: CreateCaseRequest,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    return store.create_case(
        organization_id=ctx.organization_id,
        user_id=ctx.user_id,
        title=body.title,
        description=body.description,
        priority=body.priority,
        tags=body.tags,
        is_private=body.is_private,
    )


@router.get("/{case_id}")
async def get_case(case_id: str) -> dict[str, Any]:
    case = store.get_case(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    return case
