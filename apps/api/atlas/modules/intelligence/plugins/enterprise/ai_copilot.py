from __future__ import annotations

from atlas.modules.intelligence.plugins.enterprise._base import StaticEnterpriseModule, StaticModuleSpec


class AICopilotModule(StaticEnterpriseModule):
    id = "ai_copilot"
    name = "AI Investigation Copilot"
    description = "Explains findings and drafts investigation guidance"
    category = "ai"
    provider = "OpenAI"
    spec = StaticModuleSpec(
        id=id,
        name=name,
        description=description,
        category=category,
        provider=provider,
        cache_ttl=3600,
        confidence=0.82,
        risk_impact=0.02,
        evidence_prefix="ai-copilot",
        graph_type="Evidence",
        normalized_data={"summary": None, "recommendations": [], "notes": []},
        raw_data={"capabilities": ["Explain Findings", "Executive Summary", "Relationship Explanation", "Threat Hunting Suggestions"]},
    )
