from __future__ import annotations

import json
from typing import Any

from atlas.core.config import get_settings
from atlas.core.logging import logger

TTL_DNS = 3600
TTL_WHOIS = 86400
TTL_HTTP = 1800
TTL_THREAT_INTEL = 7200
TTL_CERTIFICATE = 86400
TTL_RISK_SCORE = 900


class CacheService:
    """Redis-backed cache with graceful fallback when Redis is unavailable."""

    def __init__(self) -> None:
        self._client: Any | None = None
        self._memory: dict[str, tuple[str, float]] = {}
        self._initialized = False

    async def _get_client(self) -> Any | None:
        if self._initialized:
            return self._client
        self._initialized = True
        settings = get_settings()
        try:
            import redis.asyncio as redis

            self._client = redis.from_url(
                settings.redis_url,
                encoding="utf-8",
                decode_responses=True,
            )
            await self._client.ping()
            logger.info("cache_redis_connected")
        except Exception as exc:
            logger.warning("cache_redis_unavailable", error=str(exc))
            self._client = None
        return self._client

    async def get(self, key: str) -> Any | None:
        client = await self._get_client()
        if client:
            try:
                raw = await client.get(key)
                return json.loads(raw) if raw else None
            except Exception as exc:
                logger.warning("cache_get_failed", key=key, error=str(exc))
        entry = self._memory.get(key)
        if not entry:
            return None
        import time

        value, expires_at = entry
        if time.time() > expires_at:
            del self._memory[key]
            return None
        return json.loads(value)

    async def set(self, key: str, value: Any, ttl: int) -> None:
        payload = json.dumps(value, default=str)
        client = await self._get_client()
        if client:
            try:
                await client.setex(key, ttl, payload)
                return
            except Exception as exc:
                logger.warning("cache_set_failed", key=key, error=str(exc))
        import time

        self._memory[key] = (payload, time.time() + ttl)


cache_service = CacheService()
