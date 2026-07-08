from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

_async_session_factory: async_sessionmaker[AsyncSession] | None = None


def set_async_session_factory(factory: async_sessionmaker[AsyncSession]) -> None:
    global _async_session_factory
    _async_session_factory = factory


def get_async_session_factory() -> async_sessionmaker[AsyncSession]:
    if _async_session_factory is None:
        raise RuntimeError(
            "Database not initialized. Ensure DATABASE_URL is set and the app lifespan has run."
        )
    return _async_session_factory
