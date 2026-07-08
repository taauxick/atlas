from __future__ import annotations

from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from atlas.core.response import success_response
from atlas.utils.target import detect_target_type, normalize_target

router = APIRouter(prefix="/targets", tags=["targets"])


class TargetRequest(BaseModel):
    target: str


async def _handle_target(target: str) -> dict[str, Any]:
    target_type = detect_target_type(target)
    return {
        "target": target,
        "targetType": target_type.value,
        "normalizedTarget": normalize_target(target, target_type),
    }


@router.post("/domain")
@router.post("/url")
@router.post("/ip")
@router.post("/email")
@router.post("/asn")
@router.post("/hash")
async def create_target(body: TargetRequest) -> dict[str, Any]:
    return success_response(await _handle_target(body.target))
