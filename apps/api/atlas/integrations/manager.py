from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from atlas.core.logging import logger
from atlas.integrations.base import ProviderAdapter, ProviderHealth, ProviderState


@dataclass(slots=True)
class ManagedProvider:
    adapter: ProviderAdapter
    state: ProviderState


class APIManager:
    def __init__(self) -> None:
        self._providers: dict[str, ManagedProvider] = {}

    def register(self, adapter: ProviderAdapter, state: ProviderState | None = None) -> None:
        provider_state = state or ProviderState(
            name=adapter.name,
            base_url=adapter.base_url,
        )
        self._providers[adapter.name] = ManagedProvider(adapter=adapter, state=provider_state)
        logger.info("provider_registered", provider=adapter.name, base_url=adapter.base_url)

    def list_providers(self) -> list[dict[str, Any]]:
        return [
            {
                "name": item.state.name,
                "baseUrl": item.state.base_url,
                "quota": item.state.quota,
                "remainingCredits": item.state.remaining_credits,
                "retryPolicy": item.state.retry_policy,
                "timeoutSeconds": item.state.timeout_seconds,
                "priority": item.state.priority,
                "cacheSeconds": item.state.cache_seconds,
                "health": item.state.health.value,
            }
            for item in self._providers.values()
        ]

    async def health_check(self) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        for provider in self._providers.values():
            try:
                health = await provider.adapter.health()
                provider.state.health = health
            except Exception as exc:  # pragma: no cover - defensive boundary
                logger.warning("provider_health_failed", provider=provider.state.name, error=str(exc))
                provider.state.health = ProviderHealth.UNHEALTHY
            results.append(
                {
                    "name": provider.state.name,
                    "health": provider.state.health.value,
                }
            )
        return results


api_manager = APIManager()
