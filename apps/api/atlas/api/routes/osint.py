from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Query

from atlas.core.response import success_response

router = APIRouter(prefix="/osint", tags=["osint"])


async def _empty_osint(module: str, target: str) -> dict[str, Any]:
    return success_response({"module": module, "target": target, "data": []})


@router.get("/whois")
async def whois(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("whois", target)


@router.get("/rdap")
async def rdap(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("rdap", target)


@router.get("/dns")
async def dns(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("dns", target)


@router.get("/passive-dns")
async def passive_dns(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("passive-dns", target)


@router.get("/subdomains")
async def subdomains(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("subdomains", target)


@router.get("/certificates")
async def certificates(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("certificates", target)


@router.get("/http")
async def http(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("http", target)


@router.get("/security-headers")
async def security_headers(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("security-headers", target)


@router.get("/cookies")
async def cookies(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("cookies", target)


@router.get("/technologies")
async def technologies(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("technologies", target)


@router.get("/javascript")
async def javascript(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("javascript", target)


@router.get("/api-discovery")
async def api_discovery(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("api-discovery", target)


@router.get("/screenshots")
async def screenshots(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("screenshots", target)


@router.get("/ocr")
async def ocr(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("ocr", target)


@router.get("/metadata")
async def metadata(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("metadata", target)


@router.get("/exif")
async def exif(target: str = Query(..., min_length=1)) -> dict[str, Any]:
    return await _empty_osint("exif", target)
