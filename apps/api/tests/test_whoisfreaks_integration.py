import pytest

from atlas.integrations.whoisfreaks import whoisfreaks_adapter


@pytest.mark.asyncio
async def test_whoisfreaks_live_lookup():
    """Requires WHOISFREAKS_API_KEY in environment."""
    from atlas.core.config import get_settings

    if not get_settings().whoisfreaks_api_key:
        pytest.skip("WHOISFREAKS_API_KEY not configured")

    payload = await whoisfreaks_adapter.lookup("google.com")
    assert payload.get("status") is True
    assert payload.get("domain_name") == "google.com"

    normalized = whoisfreaks_adapter.normalize(payload)
    assert normalized["source"] == "whoisfreaks"
    assert normalized["domain"] == "google.com"
    assert normalized["registrar"]
