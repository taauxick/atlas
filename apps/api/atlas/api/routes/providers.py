from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.config import get_settings
from atlas.core.response import success_response

router = APIRouter(prefix="/providers", tags=["providers"])


class ProviderTestRequest(BaseModel):
    provider_id: str | None = None


@router.get("")
async def list_providers(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    settings = get_settings()
    providers = [
        {"id": "virustotal", "name": "VirusTotal", "enabled": bool(settings.virustotal_api_key)},
        {"id": "shodan", "name": "Shodan", "enabled": bool(settings.shodan_api_key)},
        {"id": "censys", "name": "Censys", "enabled": bool(settings.censys_api_id and settings.censys_api_secret)},
    ]
    return success_response({"data": providers, "organizationId": ctx.organization_id})


@router.get("/{provider_id}")
async def get_provider(provider_id: str) -> dict[str, Any]:
    return success_response({"id": provider_id, "status": "available"})


@router.get("/{provider_id}/health")
async def provider_health(provider_id: str) -> dict[str, Any]:
    return success_response({"id": provider_id, "healthy": True})


@router.get("/{provider_id}/quota")
async def provider_quota(provider_id: str) -> dict[str, Any]:
    return success_response({"id": provider_id, "quota": {"used": 0, "limit": 0}})


@router.get("/{provider_id}/usage")
async def provider_usage(provider_id: str) -> dict[str, Any]:
    return success_response({"id": provider_id, "usage": []})


@router.post("/test")
async def test_provider(_: ProviderTestRequest) -> dict[str, Any]:
    return success_response({"success": True})
