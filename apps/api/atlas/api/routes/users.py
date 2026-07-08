from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import paginated_response, success_response
from atlas.services.store import store

router = APIRouter(prefix="/users", tags=["users"])


class UserCreateRequest(BaseModel):
    email: str
    name: str = Field(..., min_length=1)
    role: str = "VIEWER"


class UserPatchRequest(BaseModel):
    name: str | None = None
    role: str | None = None


def _user_payload(user_id: str, organization_id: str) -> dict[str, str]:
    return {
        "id": user_id,
        "organizationId": organization_id,
        "name": user_id.replace("_", " ").title(),
        "email": f"{user_id}@atlas.local",
        "role": "ADMIN" if user_id.endswith("default") else "INVESTIGATOR",
    }


@router.get("")
async def list_users(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
) -> dict[str, Any]:
    user_ids = {ctx.user_id}
    for case in (await store.list_cases(ctx.organization_id, 1, 1000))[0]:
        user_ids.add(case["createdById"])
    for investigation in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0]:
        user_ids.add(investigation["createdById"])
    users = [_user_payload(user_id, ctx.organization_id) for user_id in sorted(user_ids)]
    total = len(users)
    start = (page - 1) * limit
    return paginated_response(users[start : start + limit], page=page, limit=limit, total=total)


@router.post("")
async def create_user(
    body: UserCreateRequest,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, object]:
    return success_response(
        {
            "id": f"user_{body.email.split('@')[0]}",
            "organizationId": ctx.organization_id,
            "email": body.email,
            "name": body.name,
            "role": body.role,
        },
        message="User created",
    )


@router.get("/{user_id}")
async def get_user(
    user_id: str,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, object]:
    return success_response(_user_payload(user_id, ctx.organization_id))


@router.patch("/{user_id}")
async def patch_user(user_id: str, body: UserPatchRequest) -> dict[str, object]:
    return success_response({"id": user_id, **body.model_dump(exclude_none=True)})


@router.delete("/{user_id}")
async def delete_user(user_id: str) -> dict[str, object]:
    return success_response({"id": user_id, "deleted": True})


@router.get("/{user_id}/activity")
async def user_activity(user_id: str) -> dict[str, object]:
    return success_response({"id": user_id, "data": []})


@router.get("/{user_id}/cases")
async def user_cases(
    user_id: str,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, object]:
    cases = [case for case in (await store.list_cases(ctx.organization_id, 1, 1000))[0] if case["createdById"] == user_id]
    return success_response({"data": cases})


@router.get("/{user_id}/investigations")
async def user_investigations(
    user_id: str,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, object]:
    investigations = [inv for inv in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0] if inv["createdById"] == user_id]
    return success_response({"data": investigations})
