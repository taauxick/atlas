from __future__ import annotations

from typing import Any

from fastapi import APIRouter

from atlas.core.response import success_response

router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("")
async def list_audit() -> dict[str, Any]:
    return success_response({"data": []})


@router.get("/{audit_id}")
async def get_audit(audit_id: str) -> dict[str, Any]:
    return success_response({"id": audit_id, "data": {}})
