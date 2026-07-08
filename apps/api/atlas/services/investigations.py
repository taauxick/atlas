from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from atlas.audit.logger import AuditEvent, AuditLogger, audit_logger
from atlas.core.exceptions import NotFoundError
from atlas.modules.collectors.base import TargetType
from atlas.repositories.investigations import InvestigationRepository
from atlas.services.investigation_engine import investigation_engine


class InvestigationService:
    def __init__(
        self,
        repository: InvestigationRepository | None = None,
        audit: AuditLogger | None = None,
    ) -> None:
        self.repository = repository or InvestigationRepository()
        self.audit = audit or audit_logger

    async def list_investigations(
        self,
        organization_id: str,
        case_id: str | None = None,
        page: int = 1,
        limit: int = 20,
    ) -> tuple[list[dict], int]:
        return await self.repository.list_investigations(
            organization_id, case_id, page, limit
        )

    async def get_investigation(
        self, investigation_id: str, organization_id: str
    ) -> dict:
        investigation = await self.repository.get_investigation(
            investigation_id, organization_id
        )
        if not investigation:
            raise NotFoundError("Investigation not found")
        return investigation

    async def get_evidence(
        self, investigation_id: str, organization_id: str
    ) -> list[dict[str, Any]]:
        await self.get_investigation(investigation_id, organization_id)
        return await self.repository.get_evidence(investigation_id)

    async def create_investigation(
        self,
        organization_id: str,
        user_id: str,
        case_id: str,
        target: str,
        target_type: str | None = None,
    ) -> dict:
        case = await self.repository.get_case(case_id)
        if not case or case["organizationId"] != organization_id:
            raise NotFoundError("Case not found")

        investigation = await self.repository.create_investigation(
            organization_id=organization_id,
            case_id=case_id,
            user_id=user_id,
            target=target,
            target_type=target_type,
        )

        await self.audit.record(
            AuditEvent(
                action="investigation.created",
                actor_id=user_id,
                organization_id=organization_id,
                metadata={
                    "investigation_id": investigation["id"],
                    "target": target,
                    "case_id": case_id,
                },
            )
        )
        return investigation

    async def run_investigation(
        self,
        investigation_id: str,
        target: str,
        target_type: str,
        normalized_target: str,
        organization_id: str,
        case_id: str,
    ) -> None:
        await self.repository.update_investigation(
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

        evidence_items: list[dict[str, Any]] = []
        for result in results:
            for item in result.get("evidence", []):
                evidence_items.append(
                    {
                        "id": f"ev_{len(evidence_items) + 1}",
                        "investigationId": investigation_id,
                        **item,
                    }
                )

        await self.repository.add_evidence(investigation_id, evidence_items)
        risk_level, risk_score = investigation_engine.calculate_risk(results)

        await self.repository.update_investigation(
            investigation_id,
            status="COMPLETED",
            riskLevel=risk_level,
            riskScore=risk_score,
            completedAt=datetime.now(timezone.utc).isoformat(),
            summary=(
                f"Collected {len(evidence_items)} evidence items "
                f"from {len(results)} collectors."
            ),
        )

        await self.audit.record(
            AuditEvent(
                action="investigation.completed",
                actor_id="system",
                organization_id=organization_id,
                metadata={
                    "investigation_id": investigation_id,
                    "evidence_count": len(evidence_items),
                    "risk_level": risk_level,
                },
            )
        )
