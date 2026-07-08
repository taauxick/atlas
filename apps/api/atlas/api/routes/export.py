from __future__ import annotations

from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from atlas.core.response import success_response

router = APIRouter(prefix="/export", tags=["exports"])


class ExportRequest(BaseModel):
    id: str | None = None


@router.post("/pdf")
@router.post("/html")
@router.post("/json")
@router.post("/stix")
@router.post("/taxii")
@router.post("/zip")
async def export_any(_: ExportRequest) -> dict[str, Any]:
    return success_response({"jobId": "export_queued", "status": "queued"})
