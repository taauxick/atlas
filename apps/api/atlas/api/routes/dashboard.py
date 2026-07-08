from typing import Annotated, Any

from fastapi import APIRouter, Depends

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import success_response
from atlas.modules.collectors.registry import collector_registry
from atlas.services.store import store

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/stats")
async def get_stats(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    return success_response(await store.dashboard_stats(ctx.organization_id))


@router.get("/collectors")
async def get_collectors() -> dict[str, Any]:
    return success_response(collector_registry.list_all())
