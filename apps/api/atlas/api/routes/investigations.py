from datetime import datetime, timezone
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.services.investigation_engine import investigation_engine
from atlas.services.store import store
from atlas.utils.target import detect_target_type, normalize_target

router = APIRouter(prefix="/investigations", tags=["investigations"])


class CreateInvestigationRequest(BaseModel):
    case_id: str = Field(..., alias="caseId")
    target: str = Field(..., min_length=1, max_length=2048)
    target_type: str | None = Field(None, alias="targetType")

    model_config = {"populate_by_name": True}

@router.get("")
async def list_investigations(
    ctx: Annotated[RequestContext, Depends(get_request_context)],
    case_id: str | None = Query(None, alias="caseId"),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
) -> dict[str, Any]:
    items, total = store.list_investigations(
        ctx.organization_id, case_id, page, limit
    )
    return {
        "data": items,
        "meta": {
            "page": page,
            "limit": limit,
            "total": total,
            "totalPages": max(1, (total + limit - 1) // limit),
        },
    }


@router.post("", status_code=201)
async def create_investigation(
    body: CreateInvestigationRequest,
    background_tasks: BackgroundTasks,
    ctx: Annotated[RequestContext, Depends(get_request_context)],
) -> dict[str, Any]:
    case = store.get_case(body.case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")

    investigation = store.create_investigation(
        organization_id=ctx.organization_id,
        case_id=body.case_id,
        user_id=ctx.user_id,
        target=body.target,
        target_type=body.target_type,
    )

    background_tasks.add_task(
        _run_investigation_async,
        investigation["id"],
        investigation["target"],
        investigation["targetType"],
        investigation["normalizedTarget"],
        ctx.organization_id,
        body.case_id,
    )

    return investigation


async def _run_investigation_async(
    investigation_id: str,
    target: str,
    target_type: str,
    normalized_target: str,
    organization_id: str,
    case_id: str,
) -> None:
    from atlas.modules.collectors.base import TargetType

    store.update_investigation(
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

    store.add_evidence(investigation_id, all_evidence)
    risk_level, risk_score = investigation_engine.calculate_risk(results)

    store.update_investigation(
        investigation_id,
        status="COMPLETED",
        riskLevel=risk_level,
        riskScore=risk_score,
        completedAt=datetime.now(timezone.utc).isoformat(),
        summary=f"Collected {len(all_evidence)} evidence items from {len(results)} collectors.",
    )


@router.get("/{investigation_id}")
async def get_investigation(investigation_id: str) -> dict[str, Any]:
    investigation = store.get_investigation(investigation_id)
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return investigation


@router.get("/{investigation_id}/evidence")
async def get_investigation_evidence(investigation_id: str) -> dict[str, Any]:
    investigation = store.get_investigation(investigation_id)
    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return {"data": store.get_evidence(investigation_id)}

