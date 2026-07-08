from atlas.modules.collectors.registry import collector_registry


def test_collectors_loaded_from_plugins():
    collectors = collector_registry.list_all()
    ids = {item["id"] for item in collectors}
    assert {"dns", "http", "whois"}.issubset(ids)


def test_collector_manifest_fields():
    for collector in collector_registry.list_all():
        assert collector["name"]
        assert collector["description"]
        assert collector["category"]
        assert collector["version"]
        assert collector["targetTypes"]
