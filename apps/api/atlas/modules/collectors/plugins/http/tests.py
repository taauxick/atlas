from atlas.modules.collectors.plugins.http.normalizer import normalize_http_response


def test_normalize_http_response() -> None:
    result = normalize_http_response(
        url="https://example.com",
        status_code=200,
        headers={"server": "nginx", "content-type": "text/html"},
        security_header_keys=("strict-transport-security",),
        redirect_chain=[],
        content_length=1256,
    )
    assert result["status_code"] == 200
    assert result["server"] == "nginx"
    assert result["security_headers"] == {}
