from __future__ import annotations

from atlas.modules.intelligence.base import IntelligenceModule, ModuleContext, ModuleResult


class WHOISModule(IntelligenceModule):
    id = "whois"
    name = "WHOIS"
    description = "Collects registrar and domain ownership details"
    category = "domain"
    provider = "WhoisXML"
    cache_ttl = 86400

    async def validate(self, context: ModuleContext) -> None:
        if not context.normalized_target:
            raise ValueError("Normalized target is required")

    async def collect(self, context: ModuleContext) -> ModuleResult:
        return ModuleResult(
            status="success",
            confidence=0.7,
            source=self.id,
            provider=self.provider,
            cache_ttl=self.cache_ttl,
            normalized_data={
                "domain": context.normalized_target,
                "registrar": None,
                "registrationDate": None,
                "expiryDate": None,
                "status": [],
                "nameservers": [],
                "abuseEmail": None,
            },
            raw_data={"provider": self.provider},
            risk_impact=0.1,
            graph_nodes=[{"type": "Domain", "id": context.normalized_target}],
        )

    async def normalize(self, result: ModuleResult) -> ModuleResult:
        return result

    async def correlate(self, result: ModuleResult) -> ModuleResult:
        return result

    async def calculateRisk(self, result: ModuleResult) -> ModuleResult:
        return result

    async def saveEvidence(self, result: ModuleResult) -> ModuleResult:
        return result

    async def cleanup(self, context: ModuleContext) -> None:
        return None

    async def healthCheck(self) -> dict[str, object]:
        return {"status": "healthy", "module": self.id, "provider": self.provider}
