from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Annotated

from fastapi import Depends, Header

from atlas.audit.logger import AuditLogger, audit_logger
from atlas.core.config import get_settings
from atlas.core.exceptions import UnauthorizedError
from atlas.services.cases import CaseService
from atlas.services.investigations import InvestigationService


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
    settings = get_settings()
    org_id = x_organization_id or "org_default"
    user_id = x_user_id or "user_default"

    if not settings.debug and (
        org_id == "org_default" or user_id == "user_default"
    ):
        raise UnauthorizedError(
            "Authentication required",
            errors=[{"code": "missing_credentials", "message": "Valid credentials required"}],
        )

    return RequestContext(
        organization_id=org_id,
        user_id=user_id,
        request_id=x_request_id,
    )


@lru_cache
def get_case_service() -> CaseService:
    return CaseService()


@lru_cache
def get_investigation_service() -> InvestigationService:
    return InvestigationService()


def get_audit_logger() -> AuditLogger:
    return audit_logger


CaseServiceDep = Annotated[CaseService, Depends(get_case_service)]
InvestigationServiceDep = Annotated[
    InvestigationService, Depends(get_investigation_service)
]
AuditLoggerDep = Annotated[AuditLogger, Depends(get_audit_logger)]
RequestContextDep = Annotated[RequestContext, Depends(get_request_context)]
