from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import paginated_response, success_response

router = APIRouter(prefix="/workspaces", tags=["workspaces"])


class WorkspaceCreateRequest(BaseModel):
    name: str


class WorkspacePatchRequest(BaseModel):
    name: str | None = None


@router.get("")
async def list_workspaces(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    return paginated_response(
        [
            {
                "id": ctx.organization_id,
                "name": ctx.organization_id.replace("_", " ").title(),
                "organizationId": ctx.organization_id,
            }
        ],
        page=1,
        limit=20,
        total=1,
    )


@router.post("")
async def create_workspace(body: WorkspaceCreateRequest) -> dict[str, Any]:
    return success_response({"id": f"ws_{body.name.lower().replace(' ', '_')}", "name": body.name}, message="Workspace created")


@router.patch("/{workspace_id}")
async def patch_workspace(workspace_id: str, body: WorkspacePatchRequest) -> dict[str, Any]:
    return success_response({"id": workspace_id, **body.model_dump(exclude_none=True)})


@router.delete("/{workspace_id}")
async def delete_workspace(workspace_id: str) -> dict[str, Any]:
    return success_response({"id": workspace_id, "deleted": True})
