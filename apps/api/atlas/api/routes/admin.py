from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import success_response
from atlas.services.store import store

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/dashboard")
async def admin_dashboard(
    ctx: RequestContext = Depends(get_request_context),
) -> dict[str, Any]:
    return success_response({"cases": await store.count_cases(ctx.organization_id), "investigations": await store.count_investigations(ctx.organization_id)})


@router.get("/users")
async def admin_users() -> dict[str, Any]:
    return success_response({"data": []})


@router.get("/api-keys")
async def admin_api_keys() -> dict[str, Any]:
    return success_response({"data": []})


@router.get("/system")
async def admin_system() -> dict[str, Any]:
    return success_response({"status": "ready"})


@router.get("/logs")
async def admin_logs() -> dict[str, Any]:
    return success_response({"data": []})


@router.get("/jobs")
async def admin_jobs() -> dict[str, Any]:
    return success_response({"data": []})


@router.get("")
async def admin_status() -> dict[str, str]:
    return success_response({"status": "ready"})
