from __future__ import annotations

from uuid import uuid4

from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr, Field

from atlas.api.dependencies import RequestContext, get_request_context
from atlas.core.response import success_response

router = APIRouter(prefix="/auth", tags=["auth"])


class Credentials(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)


class PasswordChange(BaseModel):
    current_password: str = Field(..., min_length=8, alias="currentPassword")
    new_password: str = Field(..., min_length=8, alias="newPassword")

    model_config = {"populate_by_name": True}


@router.post("/signup")
async def signup(_: Credentials) -> dict[str, object]:
    return success_response({"status": "pending_verification"}, message="Signup accepted")


@router.post("/login")
async def login(_: Credentials, ctx: RequestContext = Depends(get_request_context)) -> dict[str, object]:
    return success_response(
        {
            "accessToken": f"atlas_access_{uuid4().hex}",
            "refreshToken": f"atlas_refresh_{uuid4().hex}",
            "user": {"id": ctx.user_id, "organizationId": ctx.organization_id},
        },
        message="Login successful",
    )


@router.post("/logout")
async def logout() -> dict[str, object]:
    return success_response({"loggedOut": True}, message="Logout successful")


@router.post("/refresh")
async def refresh_token() -> dict[str, object]:
    return success_response({"accessToken": f"atlas_access_{uuid4().hex}"}, message="Token refreshed")


@router.post("/google")
@router.post("/github")
@router.post("/magic-link")
async def oauth_or_magic_link() -> dict[str, object]:
    return success_response({"status": "pending"}, message="Auth flow started")


@router.post("/verify-email")
@router.post("/forgot-password")
@router.post("/reset-password")
async def password_flow() -> dict[str, object]:
    return success_response({"status": "queued"}, message="Request accepted")


@router.post("/change-password")
async def change_password(_: PasswordChange) -> dict[str, object]:
    return success_response({"updated": True}, message="Password changed")


@router.post("/mfa/enable")
@router.post("/mfa/disable")
@router.post("/mfa/verify")
async def mfa_flow() -> dict[str, object]:
    return success_response({"status": "ok"}, message="MFA operation completed")


@router.get("/me")
async def me(ctx: RequestContext = Depends(get_request_context)) -> dict[str, object]:
    return success_response({"id": ctx.user_id, "organizationId": ctx.organization_id})


@router.get("/sessions")
async def sessions() -> dict[str, object]:
    return success_response(data=[])


@router.delete("/sessions/{session_id}")
async def delete_session(session_id: str) -> dict[str, object]:
    return success_response({"id": session_id, "deleted": True}, message="Session removed")


@router.get("/health")
async def auth_health() -> dict[str, str]:
    return success_response({"status": "ready"})
