from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Protocol


class ProviderHealth(str, Enum):
    HEALTHY = "HEALTHY"
    DEGRADED = "DEGRADED"
    UNHEALTHY = "UNHEALTHY"
    DISABLED = "DISABLED"


@dataclass(slots=True)
class ProviderState:
    name: str
    base_url: str
    quota: int | None = None
    remaining_credits: int | None = None
    retry_policy: dict[str, Any] = field(default_factory=dict)
    timeout_seconds: float = 15.0
    priority: int = 100
    cache_seconds: int = 300
    health: ProviderHealth = ProviderHealth.DISABLED


class ProviderAdapter(Protocol):
    name: str
    base_url: str

    async def authenticate(self) -> None: ...
    async def health(self) -> ProviderHealth: ...
    async def lookup(self, query: str, **kwargs: Any) -> dict[str, Any]: ...
    def normalize(self, payload: dict[str, Any]) -> dict[str, Any]: ...
    def rate_limit(self) -> dict[str, Any]: ...
    def cache(self, key: str, payload: dict[str, Any], ttl: int) -> None: ...
