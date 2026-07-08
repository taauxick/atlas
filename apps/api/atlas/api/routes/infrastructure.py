from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Query

from atlas.core.response import success_response

router = APIRouter(prefix="/infrastructure", tags=["infrastructure"])


async def _empty_infra(module: str, target: str) -> dict[str, Any]:
    return success_response({"module": module, "target": target, "data": []})


@router.get("/asn")
async def asn(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("asn", target)


@router.get("/bgp")
async def bgp(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("bgp", target)


@router.get("/geolocation")
async def geolocation(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("geolocation", target)


@router.get("/cdn")
async def cdn(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("cdn", target)


@router.get("/waf")
async def waf(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("waf", target)


@router.get("/reverse-ip")
async def reverse_ip(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("reverse-ip", target)


@router.get("/reverse-whois")
async def reverse_whois(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("reverse-whois", target)


@router.get("/origin-ip")
async def origin_ip(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("origin-ip", target)


@router.get("/traceroute")
async def traceroute(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_infra("traceroute", target)
