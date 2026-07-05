from __future__ import annotations

from atlas.repositories.cases import CaseRepository


class CaseService:
    def __init__(self, repository: CaseRepository | None = None) -> None:
        self.repository = repository or CaseRepository(session=None)  # type: ignore[arg-type]

    async def list_cases(self, organization_id: str, page: int = 1, limit: int = 20):
        return await self.repository.list_cases(organization_id, page, limit)

    async def create_case(
        self,
        organization_id: str,
        user_id: str,
        title: str,
        description: str | None = None,
        priority: str = "MEDIUM",
        tags: list[str] | None = None,
        is_private: bool = False,
    ):
        return await self.repository.create_case(
            organization_id=organization_id,
            user_id=user_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            is_private=is_private,
        )
