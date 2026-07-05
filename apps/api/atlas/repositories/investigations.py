from __future__ import annotations

from atlas.repositories.base import Repository
from atlas.services.store import store


class InvestigationRepository(Repository):
    async def list_investigations(
        self,
        organization_id: str,
        case_id: str | None = None,
        page: int = 1,
        limit: int = 20,
    ):
        return store.list_investigations(organization_id, case_id, page, limit)

    async def create_investigation(
        self,
        organization_id: str,
        user_id: str,
        case_id: str,
        target: str,
        target_type: str | None = None,
    ):
        return store.create_investigation(
            organization_id=organization_id,
            case_id=case_id,
            user_id=user_id,
            target=target,
            target_type=target_type,
        )
