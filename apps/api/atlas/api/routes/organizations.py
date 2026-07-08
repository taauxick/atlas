from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import paginated_response, success_response
from atlas.services.store import store

router = APIRouter(prefix="/organizations", tags=["organizations"])


class OrganizationCreateRequest(BaseModel):
    name: str = Field(..., min_length=1)


class OrganizationPatchRequest(BaseModel):
    name: str | None = None


def _organization_payload(organization_id: str) -> dict[str, object]:
    return {
        "id": organization_id,
        "name": organization_id.replace("_", " ").title(),
        "memberCount": 0,
    }


@router.get("")
async def list_organizations(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
) -> dict[str, Any]:
    organizations = [_organization_payload(ctx.organization_id)]
    return paginated_response(organizations, page=page, limit=limit, total=len(organizations))


@router.post("")
async def create_organization(body: OrganizationCreateRequest) -> dict[str, object]:
    return success_response({"id": f"org_{body.name.lower().replace(' ', '_')}", "name": body.name}, message="Organization created")


@router.patch("/{organization_id}")
async def patch_organization(organization_id: str, body: OrganizationPatchRequest) -> dict[str, object]:
    return success_response({"id": organization_id, **body.model_dump(exclude_none=True)})


@router.delete("/{organization_id}")
async def delete_organization(organization_id: str) -> dict[str, object]:
    return success_response({"id": organization_id, "deleted": True})


@router.get("/{organization_id}/members")
async def organization_members(organization_id: str) -> dict[str, object]:
    return success_response({"data": [{"id": "user_default", "organizationId": organization_id, "role": "ADMIN"}]})


@router.post("/{organization_id}/invite")
async def invite_member(organization_id: str) -> dict[str, object]:
    return success_response({"organizationId": organization_id, "invited": True}, message="Invite queued")


@router.delete("/{organization_id}/members/{member_id}")
async def remove_member(organization_id: str, member_id: str) -> dict[str, object]:
    return success_response({"organizationId": organization_id, "memberId": member_id, "removed": True})
