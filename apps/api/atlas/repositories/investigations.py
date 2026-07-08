from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from sqlalchemy import func, select

from atlas.models.entities import Evidence, Investigation
from atlas.repositories.base import Repository


class InvestigationRepository(Repository):
    async def list_investigations(
        self,
        organization_id: str,
        case_id: str | None = None,
        page: int = 1,
        limit: int = 20,
    ) -> tuple[list[dict[str, Any]], int]:
        statement = select(Investigation).where(Investigation.organization_id == organization_id, Investigation.deleted_at.is_(None))
        if case_id is not None:
            statement = statement.where(Investigation.case_id == case_id)
        total = await self.session.scalar(select(func.count()).select_from(statement.subquery()))
        items = await self.session.scalars(statement.order_by(Investigation.created_at.desc()).offset((page - 1) * limit).limit(limit))
        return [self._serialize_investigation(item) for item in items.all()], int(total or 0)

    async def get_investigation(self, investigation_id: str) -> dict[str, Any] | None:
        investigation = await self.session.get(Investigation, investigation_id)
        if not investigation or investigation.deleted_at is not None:
            return None
        return self._serialize_investigation(investigation)

    async def create_investigation(
        self,
        organization_id: str,
        user_id: str,
        case_id: str,
        target: str,
        target_type: str | None = None,
    ) -> dict[str, Any]:
        from atlas.utils.target import detect_target_type, normalize_target

        detected_type = target_type or detect_target_type(target).value
        investigation = Investigation(
            organization_id=organization_id,
            created_by_id=user_id,
            case_id=case_id,
            target=target,
            target_type=detected_type,
            normalized_target=normalize_target(target, detect_target_type(target)),
        )
        self.session.add(investigation)
        await self.session.flush()
        await self.session.refresh(investigation)
        return self._serialize_investigation(investigation)

    async def update_investigation(self, investigation_id: str, **updates: Any) -> dict[str, Any] | None:
        investigation = await self.session.get(Investigation, investigation_id)
        if not investigation or investigation.deleted_at is not None:
            return None
        datetime_fields = {"started_at", "completed_at", "closed_at"}
        for key, value in updates.items():
            mapped_key = {
                "riskLevel": "risk_level",
                "riskScore": "risk_score",
                "startedAt": "started_at",
                "completedAt": "completed_at",
                "normalizedTarget": "normalized_target",
                "targetType": "target_type",
            }.get(key, key)
            if mapped_key in datetime_fields and isinstance(value, str):
                value = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if hasattr(investigation, mapped_key):
                setattr(investigation, mapped_key, value)
        investigation.version += 1
        investigation.updated_at = datetime.now(timezone.utc)
        await self.session.flush()
        await self.session.refresh(investigation)
        return self._serialize_investigation(investigation)

    async def delete_investigation(self, investigation_id: str) -> bool:
        investigation = await self.session.get(Investigation, investigation_id)
        if not investigation or investigation.deleted_at is not None:
            return False
        investigation.deleted_at = datetime.now(timezone.utc)
        await self.session.flush()
        return True

    async def add_evidence(self, investigation_id: str, items: list[dict[str, Any]]) -> None:
        investigation = await self.session.get(Investigation, investigation_id)
        if not investigation:
            raise ValueError(f"Unknown investigation: {investigation_id}")
        for item in items:
            evidence = Evidence(
                organization_id=investigation.organization_id,
                created_by_id=investigation.created_by_id,
                investigation_id=investigation_id,
                type=item["type"],
                source=item["source"],
                title=item["title"],
                data=item["data"],
                sha256=item["sha256"],
            )
            self.session.add(evidence)
        await self.session.flush()

    async def get_evidence(self, investigation_id: str) -> list[dict[str, Any]]:
        items = await self.session.scalars(select(Evidence).where(Evidence.investigation_id == investigation_id).order_by(Evidence.collected_at.desc()))
        return [self._serialize_evidence(item) for item in items.all()]

    async def get_evidence_item(self, evidence_id: str) -> dict[str, Any] | None:
        evidence = await self.session.get(Evidence, evidence_id)
        if not evidence:
            return None
        return self._serialize_evidence(evidence)

    async def delete_evidence(self, evidence_id: str) -> bool:
        evidence = await self.session.get(Evidence, evidence_id)
        if not evidence:
            return False
        await self.session.delete(evidence)
        await self.session.flush()
        return True

    async def list_all_evidence(self, organization_id: str) -> list[dict[str, Any]]:
        items = await self.session.scalars(select(Evidence).join(Investigation, Evidence.investigation_id == Investigation.id).where(Investigation.organization_id == organization_id).order_by(Evidence.collected_at.desc()))
        return [self._serialize_evidence(item) for item in items.all()]

    async def investigation_timeline(self, investigation_id: str) -> list[dict[str, Any]]:
        investigation = await self.session.get(Investigation, investigation_id)
        if not investigation:
            return []
        timeline: list[dict[str, Any]] = [{"id": f"{investigation_id}:created", "type": "investigation_created", "timestamp": investigation.created_at.isoformat(), "title": "Investigation created", "details": investigation.target}]
        if investigation.started_at:
            timeline.append({"id": f"{investigation_id}:started", "type": "investigation_started", "timestamp": investigation.started_at.isoformat(), "title": "Investigation started", "details": investigation.status})
        if investigation.completed_at:
            timeline.append({"id": f"{investigation_id}:completed", "type": "investigation_completed", "timestamp": investigation.completed_at.isoformat(), "title": "Investigation completed", "details": investigation.summary})
        for item in await self.get_evidence(investigation_id):
            timeline.append({"id": item["id"], "type": "evidence_collected", "timestamp": item["collectedAt"], "title": item["title"], "details": item["source"]})
        timeline.sort(key=lambda x: x.get("timestamp", ""))
        return timeline

    async def investigation_progress(self, investigation_id: str) -> dict[str, Any] | None:
        investigation = await self.session.get(Investigation, investigation_id)
        if not investigation:
            return None
        evidence_count = await self.session.scalar(select(func.count()).select_from(Evidence).where(Evidence.investigation_id == investigation_id))
        progress = {"QUEUED": 5, "RUNNING": 35, "CORRELATING": 55, "ANALYZING": 75, "COMPLETED": 100, "FAILED": 100, "CANCELLED": 100}.get(investigation.status, 0)
        return {"investigationId": investigation_id, "status": investigation.status, "progress": progress, "evidenceCount": int(evidence_count or 0), "riskScore": investigation.risk_score}

    def _serialize_investigation(self, investigation: Investigation) -> dict[str, Any]:
        return {
            "id": investigation.id,
            "organizationId": investigation.organization_id,
            "caseId": investigation.case_id,
            "target": investigation.target,
            "targetType": investigation.target_type,
            "normalizedTarget": investigation.normalized_target,
            "status": investigation.status,
            "riskLevel": investigation.risk_level,
            "riskScore": investigation.risk_score,
            "summary": investigation.summary,
            "startedAt": investigation.started_at.isoformat() if investigation.started_at else None,
            "completedAt": investigation.completed_at.isoformat() if investigation.completed_at else None,
            "createdById": investigation.created_by_id,
            "createdAt": investigation.created_at.isoformat(),
            "updatedAt": investigation.updated_at.isoformat(),
            "evidenceCount": 0,
        }

    def _serialize_evidence(self, evidence: Evidence) -> dict[str, Any]:
        return {
            "id": evidence.id,
            "investigationId": evidence.investigation_id,
            "type": evidence.type,
            "source": evidence.source,
            "title": evidence.title,
            "data": evidence.data,
            "sha256": evidence.sha256,
            "collectedAt": evidence.collected_at.isoformat(),
            "createdAt": evidence.created_at.isoformat(),
        }
