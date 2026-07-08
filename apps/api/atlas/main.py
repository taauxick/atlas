from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from atlas import __version__
from atlas.api.router import api_router
from atlas.core.config import get_settings
from atlas.core.exceptions import register_exception_handlers
from atlas.core.logging import logger
from atlas.core.response import success_response
from atlas.integrations.base import ProviderHealth, ProviderState
from atlas.integrations.manager import api_manager
from atlas.integrations.whoisfreaks import whoisfreaks_adapter
from atlas.middleware.rate_limit import RateLimitMiddleware
from atlas.middleware.request_context import RequestContextMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    settings = get_settings()
    logger.info(
        "atlas_api_starting",
        version=__version__,
        debug=settings.debug,
        storage="memory",
    )

    if settings.whoisfreaks_api_key or settings.whoisfreaks_api_key_fallback:
        api_manager.register(
            whoisfreaks_adapter,
            ProviderState(
                name=whoisfreaks_adapter.name,
                base_url=whoisfreaks_adapter.WHOIS_URL,
                cache_seconds=86400,
                health=ProviderHealth.HEALTHY,
            ),
        )
        logger.info("whoisfreaks_provider_registered")
    else:
        logger.warning("whoisfreaks_api_key_missing")

    yield
    logger.info("atlas_api_shutdown")


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Enterprise Website Intelligence & OSINT Investigation Platform",
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    register_exception_handlers(app)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(RateLimitMiddleware)
    app.add_middleware(RequestContextMiddleware)

    @app.get("/health")
    async def health() -> dict:
        return success_response(
            {"status": "healthy", "version": __version__, "storage": "memory"},
            message="Service healthy",
        )

    app.include_router(api_router)

    return app


app = create_app()
