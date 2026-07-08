from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import success_response
from atlas.services.store import store

router = APIRouter(prefix="/graph", tags=["graph"])


@router.get("")
async def get_graph(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    nodes = [
        {"id": case["id"], "type": "case", "label": case["title"]}
        for case in (await store.list_cases(ctx.organization_id, 1, 1000))[0]
    ]
    nodes.extend(
        {
            "id": investigation["id"],
            "type": "investigation",
            "label": investigation["target"],
        }
        for investigation in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0]
    )
    edges = [
        {"source": investigation["caseId"], "target": investigation["id"], "type": "contains"}
        for investigation in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0]
    ]
    return success_response({"nodes": nodes, "edges": edges})


@router.get("/nodes")
async def get_nodes(ctx: Annotated[RequestContext, Depends(get_request_context)]) -> dict[str, Any]:
    return success_response({"data": [{"id": case["id"], "type": "case"} for case in (await store.list_cases(ctx.organization_id, 1, 1000))[0]]})


@router.get("/edges")
async def get_edges(ctx: Annotated[RequestContext, Depends(get_request_context)]) -> dict[str, Any]:
    return success_response({"data": [{"source": investigation["caseId"], "target": investigation["id"]} for investigation in (await store.list_investigations(ctx.organization_id, None, 1, 1000))[0]]})


@router.get("/export")
async def export_graph(ctx: Annotated[RequestContext, Depends(get_request_context)]) -> dict[str, Any]:
    return success_response({"format": "json", "organizationId": ctx.organization_id})
