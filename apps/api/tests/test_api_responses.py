import pytest


@pytest.mark.asyncio
async def test_health_returns_standard_response(client):
    response = await client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert body["data"]["status"] == "healthy"


@pytest.mark.asyncio
async def test_create_case_returns_standard_response(client):
    response = await client.post(
        "/api/v1/cases",
        json={"title": "Test Case", "priority": "HIGH"},
        headers={
            "X-Organization-Id": "org_default",
            "X-User-Id": "user_default",
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["success"] is True
    assert body["data"]["title"] == "Test Case"


@pytest.mark.asyncio
async def test_not_found_returns_standard_error(client):
    response = await client.get(
        "/api/v1/cases/missing-case",
        headers={
            "X-Organization-Id": "org_default",
            "X-User-Id": "user_default",
        },
    )
    assert response.status_code == 404
    body = response.json()
    assert body["success"] is False
    assert body["errors"]
