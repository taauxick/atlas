from __future__ import annotations

from atlas.audit.logger import AuditEvent, AuditLogger, audit_logger
from atlas.core.exceptions import NotFoundError
from atlas.repositories.cases import CaseRepository


class CaseService:
    def __init__(
        self,
        repository: CaseRepository | None = None,
        audit: AuditLogger | None = None,
    ) -> None:
        self.repository = repository or CaseRepository()
        self.audit = audit or audit_logger

    async def list_cases(
        self, organization_id: str, page: int = 1, limit: int = 20
    ) -> tuple[list[dict], int]:
        return await self.repository.list_cases(organization_id, page, limit)

    async def get_case(self, case_id: str, organization_id: str) -> dict:
        case = await self.repository.get_case(case_id, organization_id)
        if not case:
            raise NotFoundError("Case not found")
        return case

    async def create_case(
        self,
        organization_id: str,
        user_id: str,
        title: str,
        description: str | None = None,
        priority: str = "MEDIUM",
        tags: list[str] | None = None,
        is_private: bool = False,
    ) -> dict:
        case = await self.repository.create_case(
            organization_id=organization_id,
            user_id=user_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            is_private=is_private,
        )
        await self.audit.record(
            AuditEvent(
                action="case.created",
                actor_id=user_id,
                organization_id=organization_id,
                metadata={"case_id": case["id"], "title": title},
            )
        )
        return case
