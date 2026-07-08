from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from fastapi import Header, HTTPException, status

from atlas.core.config import get_settings

settings = get_settings()


@dataclass(frozen=True, slots=True)
class Principal:
    user_id: str
    organization_id: str
    role: str = "INVESTIGATOR"


async def get_current_principal(
    authorization: str | None = Header(default=None),
    x_organization_id: str | None = Header(default=None, alias="X-Organization-Id"),
) -> Principal:
    if not authorization and not settings.debug:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authorization token",
        )

    token = authorization.removeprefix("Bearer ").strip() if authorization else "dev-token"
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization token",
        )

    return Principal(
        user_id="user_default",
        organization_id=x_organization_id or "org_default",
    )
