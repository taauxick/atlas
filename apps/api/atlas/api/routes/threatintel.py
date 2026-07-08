from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Query

from atlas.core.response import success_response

router = APIRouter(prefix="/threatintel", tags=["threatintel"])


async def _empty_provider(provider: str, target: str) -> dict[str, Any]:
    return success_response({"provider": provider, "target": target, "matches": []})


@router.get("/virustotal")
async def virustotal(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_provider("virustotal", target)


@router.get("/otx")
async def otx(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_provider("otx", target)


@router.get("/abuseipdb")
async def abuseipdb(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_provider("abuseipdb", target)


@router.get("/urlhaus")
async def urlhaus(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_provider("urlhaus", target)


@router.get("/threatfox")
async def threatfox(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_provider("threatfox", target)


@router.get("/phishtank")
async def phishtank(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_provider("phishtank", target)


@router.get("/safebrowsing")
async def safebrowsing(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_provider("safebrowsing", target)


@router.get("/hybrid-analysis")
async def hybrid_analysis(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_provider("hybrid-analysis", target)
