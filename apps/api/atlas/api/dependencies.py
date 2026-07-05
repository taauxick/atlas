from __future__ import annotations

from dataclasses import dataclass
from typing import Annotated

from fastapi import Header


@dataclass(frozen=True, slots=True)
class RequestContext:
    organization_id: str
    user_id: str
    request_id: str | None = None


OrgHeader = Annotated[str | None, Header(alias="X-Organization-Id")]
UserHeader = Annotated[str | None, Header(alias="X-User-Id")]
RequestIdHeader = Annotated[str | None, Header(alias="X-Request-Id")]


def get_request_context(
    x_organization_id: OrgHeader = None,
    x_user_id: UserHeader = None,
    x_request_id: RequestIdHeader = None,
) -> RequestContext:
    return RequestContext(
        organization_id=x_organization_id or "org_default",
        user_id=x_user_id or "user_default",
        request_id=x_request_id,
    )
