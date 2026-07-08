from __future__ import annotations

import time
from collections import defaultdict
from typing import Callable

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse, Response

from atlas.core.exceptions import RateLimitError
from atlas.core.response import error_response


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Simple sliding-window rate limiter keyed by client IP + route."""

    def __init__(
        self,
        app: Callable,
        *,
        max_requests: int = 120,
        window_seconds: int = 60,
    ) -> None:
        super().__init__(app)
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: dict[str, list[float]] = defaultdict(list)

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        if request.url.path in {"/health", "/docs", "/redoc", "/openapi.json"}:
            return await call_next(request)

        client_ip = request.client.host if request.client else "unknown"
        key = f"{client_ip}:{request.url.path}"
        now = time.time()
        window_start = now - self.window_seconds
        self._hits[key] = [t for t in self._hits[key] if t > window_start]

        if len(self._hits[key]) >= self.max_requests:
            return JSONResponse(
                status_code=429,
                content=error_response(
                    "Rate limit exceeded",
                    errors=[{"code": RateLimitError.code, "message": "Too many requests"}],
                ),
            )

        self._hits[key].append(now)
        return await call_next(request)
