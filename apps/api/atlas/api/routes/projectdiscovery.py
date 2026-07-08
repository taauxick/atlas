from __future__ import annotations

from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from atlas.core.response import success_response

router = APIRouter(prefix="/projectdiscovery", tags=["projectdiscovery"])


class DiscoveryRequest(BaseModel):
    target: str


async def _queued(tool: str, target: str) -> dict[str, Any]:
    return success_response({"tool": tool, "target": target, "status": "queued"})


@router.post("/subfinder")
async def subfinder(body: DiscoveryRequest) -> dict[str, Any]:
    return await _queued("subfinder", body.target)


@router.post("/httpx")
async def httpx(body: DiscoveryRequest) -> dict[str, Any]:
    return await _queued("httpx", body.target)


@router.post("/dnsx")
async def dnsx(body: DiscoveryRequest) -> dict[str, Any]:
    return await _queued("dnsx", body.target)


@router.post("/katana")
async def katana(body: DiscoveryRequest) -> dict[str, Any]:
    return await _queued("katana", body.target)


@router.post("/naabu")
async def naabu(body: DiscoveryRequest) -> dict[str, Any]:
    return await _queued("naabu", body.target)


@router.post("/nuclei")
async def nuclei(body: DiscoveryRequest) -> dict[str, Any]:
    return await _queued("nuclei", body.target)


@router.post("/amass")
async def amass(body: DiscoveryRequest) -> dict[str, Any]:
    return await _queued("amass", body.target)
