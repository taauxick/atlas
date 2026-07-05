from __future__ import annotations

from dataclasses import asdict, dataclass
from urllib.parse import urlparse

from atlas.modules.collectors.base import TargetType


@dataclass(slots=True)
class CanonicalTarget:
    original: str
    protocol: str | None
    hostname: str | None
    fqdn: str | None
    root_domain: str | None
    subdomain: str | None
    tld: str | None
    port: int | None
    path: str | None
    query: str | None
    fragment: str | None
    canonical: str
    target_type: TargetType

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


class TargetNormalizer:
    id = "target_normalizer"
    name = "Target Normalizer"
    description = "Canonicalizes website intelligence targets"
    category = "core"
    provider = "internal"
    cache_ttl = 86400

    async def validate(self, context):
        if not context.target.strip():
            raise ValueError("Target cannot be empty")

    async def collect(self, context):
        parsed = urlparse(context.target if "://" in context.target else f"//{context.target}", scheme="https")
        hostname = (parsed.hostname or context.target.strip()).lower().removeprefix("www.")
        parts = hostname.split(".") if hostname else []
        root_domain = ".".join(parts[-2:]) if len(parts) >= 2 else hostname
        subdomain = ".".join(parts[:-2]) if len(parts) > 2 else None
        tld = parts[-1] if parts else None
        port = parsed.port
        canonical = parsed.geturl() if parsed.scheme else context.target.strip()
        if canonical.startswith("//"):
            canonical = f"https:{canonical}"

        from atlas.modules.intelligence.base import ModuleResult

        return ModuleResult(
            status="success",
            confidence=1.0,
            source=self.id,
            provider=self.provider,
            cache_ttl=self.cache_ttl,
            normalized_data=CanonicalTarget(
                original=context.target,
                protocol=parsed.scheme or "https",
                hostname=hostname or None,
                fqdn=hostname or None,
                root_domain=root_domain,
                subdomain=subdomain,
                tld=tld,
                port=port,
                path=parsed.path or None,
                query=parsed.query or None,
                fragment=parsed.fragment or None,
                canonical=canonical,
                target_type=context.target_type,
            ).to_dict(),
            raw_data={"target": context.target},
            evidence_id=f"target_{context.investigation_id}",
            graph_nodes=[{"type": "Target", "id": canonical, "properties": {"fqdn": hostname}}],
        )

    async def normalize(self, result):
        return result

    async def correlate(self, result):
        return result

    async def calculateRisk(self, result):
        return result

    async def saveEvidence(self, result):
        return result

    async def cleanup(self, context):
        return None

    async def healthCheck(self):
        return {"status": "healthy", "module": self.id}
