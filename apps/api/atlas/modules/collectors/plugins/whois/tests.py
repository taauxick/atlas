from types import SimpleNamespace

from atlas.modules.collectors.plugins.whois.normalizer import (
    normalize_whois,
    normalize_whoisfreaks,
)


def test_normalize_whoisfreaks() -> None:
    payload = {
        "status": True,
        "domain_name": "google.com",
        "query_time": "2026-07-03 10:04:45",
        "whois_server": "whois.verisign-grs.com",
        "domain_registered": "yes",
        "create_date": "1997-09-15",
        "update_date": "2024-08-02",
        "expiry_date": "2028-09-13",
        "domain_registrar": {
            "registrar_name": "MarkMonitor, Inc",
            "iana_id": "292",
        },
        "registrant_contact": {
            "company": "Google LLC",
            "country_name": "United States",
            "country_code": "US",
        },
        "name_servers": ["ns1.google.com", "ns2.google.com"],
        "domain_status": ["clientupdateprohibited"],
    }
    result = normalize_whoisfreaks("google.com", payload)
    assert result["domain"] == "google.com"
    assert result["source"] == "whoisfreaks"
    assert result["registrar"] == "MarkMonitor, Inc"
    assert result["org"] == "Google LLC"
    assert result["country"] == "United States"
    assert len(result["name_servers"]) == 2


def test_normalize_whois_legacy() -> None:
    record = SimpleNamespace(
        registrar="Example Registrar",
        creation_date="2020-01-01",
        expiration_date="2030-01-01",
        updated_date="2024-01-01",
        name_servers=["ns1.example.com"],
        status="clientTransferProhibited",
        emails=["admin@example.com"],
        org="Example Org",
        country="US",
    )
    result = normalize_whois("example.com", record)
    assert result["domain"] == "example.com"
    assert result["registrar"] == "Example Registrar"
    assert result["country"] == "US"
