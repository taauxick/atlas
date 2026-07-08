def test_ssl_plugin_registered():
    from atlas.modules.collectors.registry import collector_registry

    assert collector_registry.get("ssl") is not None
