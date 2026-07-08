import pytest

from atlas.modules.collectors.base import CollectorContext, TargetType
from atlas.modules.collectors.plugins.whois.collector import WHOISCollector


@pytest.mark.asyncio
async def test_whois_collector_with_whoisfreaks():
    from atlas.core.config import get_settings

    if not get_settings().whoisfreaks_api_key:
        pytest.skip("WHOISFREAKS_API_KEY not configured")

    manifest = {
        "id": "whois",
        "name": "WHOIS Lookup",
        "description": "test",
        "category": "infrastructure",
        "version": "2.0.0",
        "targetTypes": ["DOMAIN"],
        "cacheTtlSeconds": 86400,
    }
    collector = WHOISCollector(manifest)
    context = CollectorContext(
        investigation_id="inv_test",
        target="google.com",
        target_type=TargetType.DOMAIN,
        normalized_target="google.com",
        organization_id="org_test",
        case_id="case_test",
    )

    result = await collector.collect(context)
    assert result.success is True
    assert len(result.evidence) == 1
    assert result.evidence[0].source == "whoisfreaks"
    assert result.evidence[0].data["registrar"]
    assert result.evidence[0].sha256
