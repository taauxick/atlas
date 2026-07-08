from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from atlas.core.logging import logger
from atlas.database.base import Base
from atlas.models.entities import Organization, OrganizationMember


async def init_database(database_url: str) -> AsyncEngine:
    engine = create_async_engine(database_url, echo=False, pool_pre_ping=True)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    await _seed_default_organization(engine)
    logger.info("database_initialized", url=database_url.split("@")[-1])
    return engine


async def _seed_default_organization(engine: AsyncEngine) -> None:
    from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

    session_factory = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with session_factory() as session:
        existing = await session.get(Organization, "org_default")
        if existing:
            return

        organization = Organization(
            id="org_default",
            name="Default Organization",
            slug="default",
        )
        session.add(organization)
        session.add(
            OrganizationMember(
                organization_id="org_default",
                user_id="user_default",
                role="OWNER",
            )
        )
        await session.commit()
        logger.info("default_organization_seeded")
