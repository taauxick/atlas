from __future__ import annotations

from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from atlas.core.logging import logger
from atlas.core.response import error_response


class AtlasError(Exception):
    code: str = "atlas_error"
    status_code: int = 500

    def __init__(
        self,
        message: str,
        *,
        errors: list[dict[str, Any]] | None = None,
        meta: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.errors = errors
        self.meta = meta


class NotFoundError(AtlasError):
    code = "not_found"
    status_code = 404


class UnauthorizedError(AtlasError):
    code = "unauthorized"
    status_code = 401


class ForbiddenError(AtlasError):
    code = "forbidden"
    status_code = 403


class ValidationError(AtlasError):
    code = "validation_error"
    status_code = 422


class RateLimitError(AtlasError):
    code = "rate_limit_exceeded"
    status_code = 429


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AtlasError)
    async def atlas_error_handler(
        request: Request, exc: AtlasError
    ) -> JSONResponse:
        logger.warning(
            "atlas_error",
            path=str(request.url.path),
            code=exc.code,
            message=exc.message,
        )
        return JSONResponse(
            status_code=exc.status_code,
            content=error_response(
                exc.message,
                errors=exc.errors or [{"code": exc.code, "message": exc.message}],
                meta=exc.meta,
            ),
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        detail = exc.detail
        message = detail if isinstance(detail, str) else "Request failed"
        errors = detail if isinstance(detail, list) else [{"message": message}]
        return JSONResponse(
            status_code=exc.status_code,
            content=error_response(message, errors=errors),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        errors = [
            {
                "field": ".".join(str(loc) for loc in err.get("loc", [])),
                "message": err.get("msg", "Invalid value"),
                "type": err.get("type"),
            }
            for err in exc.errors()
        ]
        return JSONResponse(
            status_code=422,
            content=error_response("Validation failed", errors=errors),
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        logger.error(
            "unhandled_exception",
            path=str(request.url.path),
            error=str(exc),
        )
        return JSONResponse(
            status_code=500,
            content=error_response(
                "An unexpected error occurred",
                errors=[{"code": "internal_server_error", "message": str(exc)}],
            ),
        )
