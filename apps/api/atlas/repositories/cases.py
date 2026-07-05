from __future__ import annotations

from atlas.repositories.base import Repository
from atlas.services.store import store


class CaseRepository(Repository):
    async def list_cases(self, organization_id: str, page: int = 1, limit: int = 20):
        return store.list_cases(organization_id, page, limit)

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
        return store.create_case(
            organization_id=organization_id,
            user_id=user_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            is_private=is_private,
        )
