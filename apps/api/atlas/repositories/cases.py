from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from sqlalchemy import func, select

from atlas.models.entities import Case, Investigation
from atlas.repositories.base import Repository


class CaseRepository(Repository):
    async def list_cases(self, organization_id: str, page: int = 1, limit: int = 20) -> tuple[list[dict[str, Any]], int]:
        statement = select(Case).where(Case.organization_id == organization_id, Case.deleted_at.is_(None))
        total = await self.session.scalar(select(func.count()).select_from(statement.subquery()))
        items = await self.session.scalars(statement.order_by(Case.created_at.desc()).offset((page - 1) * limit).limit(limit))
        return [self._serialize_case(item) for item in items.all()], int(total or 0)

    async def get_case(self, case_id: str) -> dict[str, Any] | None:
        case = await self.session.get(Case, case_id)
        if not case or case.deleted_at is not None:
            return None
        return self._serialize_case(case)

    async def create_case(
        self,
        organization_id: str,
        user_id: str,
        title: str,
        description: str | None = None,
        priority: str = "MEDIUM",
        tags: list[str] | None = None,
        is_private: bool = False,
    ) -> dict[str, Any]:
        case = Case(
            organization_id=organization_id,
            created_by_id=user_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags or [],
            is_private=is_private,
        )
        self.session.add(case)
        await self.session.flush()
        await self.session.refresh(case)
        return self._serialize_case(case)

    async def update_case(self, case_id: str, **updates: Any) -> dict[str, Any] | None:
        case = await self.session.get(Case, case_id)
        if not case or case.deleted_at is not None:
            return None
        for key, value in updates.items():
            mapped_key = {"isPrivate": "is_private", "assignedToId": "assigned_to_id", "closedAt": "closed_at"}.get(key, key)
            if hasattr(case, mapped_key):
                setattr(case, mapped_key, value)
        case.version += 1
        case.updated_at = datetime.now(timezone.utc)
        await self.session.flush()
        await self.session.refresh(case)
        return self._serialize_case(case)

    async def delete_case(self, case_id: str) -> bool:
        case = await self.session.get(Case, case_id)
        if not case or case.deleted_at is not None:
            return False
        case.deleted_at = datetime.now(timezone.utc)
        await self.session.flush()
        return True

    async def duplicate_case(self, case_id: str, user_id: str | None = None) -> dict[str, Any] | None:
        case = await self.session.get(Case, case_id)
        if not case or case.deleted_at is not None:
            return None
        return await self.create_case(
            organization_id=case.organization_id,
            user_id=user_id or case.created_by_id or "system",
            title=f"Copy of {case.title}",
            description=case.description,
            priority=case.priority,
            tags=list(case.tags or []),
            is_private=case.is_private,
        )

    async def list_case_investigations(self, case_id: str) -> list[dict[str, Any]]:
        statement = select(Investigation).where(Investigation.case_id == case_id, Investigation.deleted_at.is_(None)).order_by(Investigation.created_at.desc())
        items = await self.session.scalars(statement)
        return [self._serialize_investigation(item) for item in items.all()]

    def _serialize_case(self, case: Case) -> dict[str, Any]:
        return {
            "id": case.id,
            "organizationId": case.organization_id,
            "title": case.title,
            "description": case.description,
            "status": case.status,
            "priority": case.priority,
            "tags": list(case.tags or []),
            "isPrivate": case.is_private,
            "createdById": case.created_by_id,
            "assignedToId": case.assigned_to_id,
            "createdAt": case.created_at.isoformat(),
            "updatedAt": case.updated_at.isoformat(),
            "closedAt": case.closed_at.isoformat() if case.closed_at else None,
            "investigationCount": 0,
        }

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
