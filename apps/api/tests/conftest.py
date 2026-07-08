import pytest
from httpx import ASGITransport, AsyncClient

from atlas.core.config import get_settings
from atlas.database.bootstrap import init_database
from atlas.database.session import set_async_session_factory
from atlas.main import app
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker


@pytest.fixture(scope="session")
async def initialized_app():
    settings = get_settings()
    engine = await init_database(settings.database_url)
    set_async_session_factory(
        async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)
    )
    return app


@pytest.fixture
async def client(initialized_app):
    transport = ASGITransport(app=initialized_app, lifespan="on")
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
