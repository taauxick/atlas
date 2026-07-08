from atlas.modules.collectors.plugins.dns.normalizer import normalize_dns_records


def test_normalize_dns_records() -> None:
    result = normalize_dns_records(
        domain="example.com",
        record_type="A",
        records=["93.184.216.34"],
        ttl=300,
    )
    assert result["domain"] == "example.com"
    assert result["record_type"] == "A"
    assert result["records"] == ["93.184.216.34"]
    assert result["ttl"] == 300
