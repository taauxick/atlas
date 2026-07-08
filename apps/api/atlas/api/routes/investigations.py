from datetime import datetime, timezone
from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import paginated_response, success_response
from atlas.services.investigation_engine import investigation_engine
from atlas.services.store import store
from atlas.utils.target import detect_target_type, normalize_target

router = APIRouter(prefix="/investigations", tags=["investigations"])


class CreateInvestigationRequest(BaseModel):
    case_id: str = Field(..., alias="caseId")
    target: str = Field(..., min_length=1, max_length=2048)
    target_type: str | None = Field(None, alias="targetType")

    model_config = {"populate_by_name": True}


class InvestigationActionRequest(BaseModel):
    note: str | None = None

@router.get("")
async def list_investigations(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    case_id: str | None = Query(None, alias="caseId"),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
) -> dict[str, Any]:
    items, total = await store.list_investigations(
        ctx.organization_id, case_id, page, limit
    )
    return paginated_response(items, page=page, limit=limit, total=total)


@router.post("", status_code=201)
async def create_investigation(
    body: CreateInvestigationRequest,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    case = await store.get_case(body.case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")

    investigation = await store.create_investigation(
        organization_id=ctx.organization_id,
        case_id=body.case_id,
        user_id=ctx.user_id,
        target=body.target,
        target_type=body.target_type,
    )

    await _run_investigation_async(
        investigation["id"],
        investigation["target"],
        investigation["targetType"],
        investigation["normalizedTarget"],
        ctx.organization_id,
        body.case_id,
    )

    completed = await store.get_investigation(investigation["id"])
    return success_response(completed, message="Investigation completed")


@router.post("/{investigation_id}/run")
async def run_investigation(investigation_id: str) -> dict[str, Any]:
    investigation = await store.update_investigation(
        investigation_id,
        status="RUNNING",
        startedAt=datetime.now(timezone.utc).isoformat(),
    )
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response(investigation, message="Investigation started")


@router.post("/{investigation_id}/pause")
async def pause_investigation(
    investigation_id: str, body: InvestigationActionRequest | None = None
) -> dict[str, Any]:
    investigation = await store.update_investigation(investigation_id, status="ANALYZING")
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response(investigation, message=body.note if body and body.note else "Investigation paused")


@router.post("/{investigation_id}/resume")
async def resume_investigation(investigation_id: str) -> dict[str, Any]:
    investigation = await store.update_investigation(investigation_id, status="RUNNING")
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response(investigation, message="Investigation resumed")


@router.post("/{investigation_id}/cancel")
async def cancel_investigation(investigation_id: str) -> dict[str, Any]:
    investigation = await store.update_investigation(investigation_id, status="CANCELLED")
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response(investigation, message="Investigation cancelled")


@router.get("/{investigation_id}/status")
async def investigation_status(investigation_id: str) -> dict[str, Any]:
    investigation = await store.get_investigation(investigation_id)
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response({"id": investigation_id, "status": investigation["status"]})


@router.get("/{investigation_id}/progress")
async def investigation_progress(investigation_id: str) -> dict[str, Any]:
    progress = await store.investigation_progress(investigation_id)
    if not progress:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response(progress)


@router.get("/{investigation_id}/timeline")
async def investigation_timeline(investigation_id: str) -> dict[str, Any]:
    if not await store.get_investigation(investigation_id):
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response({"data": await store.investigation_timeline(investigation_id)})


@router.get("/{investigation_id}/graph")
async def investigation_graph(investigation_id: str) -> dict[str, Any]:
    investigation = await store.get_investigation(investigation_id)
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    nodes = [
        {"id": investigation_id, "type": "investigation", "label": investigation["target"]},
        {"id": investigation["caseId"], "type": "case", "label": investigation["caseId"]},
    ]
    edges = [{"source": investigation["caseId"], "target": investigation_id, "type": "contains"}]
    return success_response({"nodes": nodes, "edges": edges})


async def _run_investigation_async(
    investigation_id: str,
    target: str,
    target_type: str,
    normalized_target: str,
    organization_id: str,
    case_id: str,
) -> None:
    from atlas.modules.collectors.base import TargetType

    await store.update_investigation(
        investigation_id,
        status="RUNNING",
        startedAt=datetime.now(timezone.utc).isoformat(),
    )

    results = await investigation_engine.run_collectors(
        investigation_id=investigation_id,
        target=target,
        target_type=TargetType(target_type),
        normalized_target=normalized_target,
        organization_id=organization_id,
        case_id=case_id,
    )

    all_evidence: list[dict[str, Any]] = []
    for result in results:
        for item in result.get("evidence", []):
            all_evidence.append(
                {
                    "id": f"ev_{len(all_evidence)+1}",
                    "investigationId": investigation_id,
                    **item,
                }
            )

    await store.add_evidence(investigation_id, all_evidence)
    risk_level, risk_score = investigation_engine.calculate_risk(results)

    await store.update_investigation(
        investigation_id,
        status="COMPLETED",
        riskLevel=risk_level,
        riskScore=risk_score,
        completedAt=datetime.now(timezone.utc).isoformat(),
        summary=f"Collected {len(all_evidence)} evidence items from {len(results)} collectors.",
    )


@router.get("/{investigation_id}")
async def get_investigation(investigation_id: str) -> dict[str, Any]:
    investigation = await store.get_investigation(investigation_id)
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response(investigation)


@router.get("/{investigation_id}/evidence")
async def get_investigation_evidence(investigation_id: str) -> dict[str, Any]:
    investigation = await store.get_investigation(investigation_id)
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return success_response(await store.get_evidence(investigation_id))

