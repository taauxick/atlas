from __future__ import annotations

from typing import Any, Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class PaginationMeta(BaseModel):
    page: int
    limit: int
    total: int
    total_pages: int = Field(alias="totalPages")

    model_config = {"populate_by_name": True}


class StandardResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str = "OK"
    data: T | None = None
    errors: list[dict[str, Any]] | None = None
    meta: dict[str, Any] | None = None

    model_config = {"populate_by_name": True}


def success_response(
    data: Any = None,
    *,
    message: str = "OK",
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return StandardResponse(
        success=True,
        message=message,
        data=data,
        errors=None,
        meta=meta,
    ).model_dump(by_alias=True, exclude_none=True)


def paginated_response(
    data: list[Any],
    *,
    page: int,
    limit: int,
    total: int,
    message: str = "OK",
) -> dict[str, Any]:
    return success_response(
        data=data,
        message=message,
        meta={
            "page": page,
            "limit": limit,
            "total": total,
            "totalPages": max(1, (total + limit - 1) // limit),
        },
    )


def error_response(
    message: str,
    *,
    errors: list[dict[str, Any]] | None = None,
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return StandardResponse(
        success=False,
        message=message,
        data=None,
        errors=errors or [{"message": message}],
        meta=meta,
    ).model_dump(by_alias=True, exclude_none=True)
