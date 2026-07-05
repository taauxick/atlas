from __future__ import annotations

from atlas.repositories.investigations import InvestigationRepository


class InvestigationService:
    def __init__(self, repository: InvestigationRepository | None = None) -> None:
        self.repository = repository or InvestigationRepository(session=None)  # type: ignore[arg-type]

    async def list_investigations(
        self,
        organization_id: str,
        case_id: str | None = None,
        page: int = 1,
        limit: int = 20,
    ):
        return await self.repository.list_investigations(
            organization_id, case_id, page, limit
        )

    async def create_investigation(
        self,
        organization_id: str,
        user_id: str,
        case_id: str,
        target: str,
        target_type: str | None = None,
    ):
        return await self.repository.create_investigation(
            organization_id=organization_id,
            case_id=case_id,
            user_id=user_id,
            target=target,
            target_type=target_type,
        )
