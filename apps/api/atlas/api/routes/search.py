from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends, Query

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import success_response
from atlas.services.store import store

router = APIRouter(prefix="/search", tags=["search"])


async def _search_records(query: str, ctx: RequestContext) -> list[dict[str, Any]]:
    normalized = query.strip().lower()
    results: list[dict[str, Any]] = []

    for case in (await store.list_cases(ctx.organization_id, 1, 1000))[0]:
        haystack = " ".join([case.get("title", ""), case.get("description") or "", case.get("id", "")]).lower()
        if normalized in haystack:
            results.append({"type": "case", "id": case["id"], "title": case["title"]})

    for investigation in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0]:
        haystack = " ".join([investigation.get("target", ""), investigation.get("summary") or "", investigation.get("id", "")]).lower()
        if normalized in haystack:
            results.append(
                {
                    "type": "investigation",
                    "id": investigation["id"],
                    "title": investigation["target"],
                    "status": investigation["status"],
                }
            )

    for evidence in await store.list_all_evidence(ctx.organization_id):
        haystack = " ".join([evidence.get("title", ""), evidence.get("source", "")]).lower()
        if normalized in haystack:
            results.append({"type": "evidence", "id": evidence["id"], "title": evidence["title"]})

    return results


@router.get("")
async def search(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    query: str = Query(..., min_length=1),
) -> dict[str, Any]:
    return success_response({"data": await _search_records(query, ctx)})


@router.get("/domain")
@router.get("/ip")
@router.get("/url")
@router.get("/email")
@router.get("/hash")
@router.get("/certificate")
@router.get("/case")
async def scoped_search(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    query: str = Query(..., min_length=1),
) -> dict[str, Any]:
    return success_response({"data": await _search_records(query, ctx)})
