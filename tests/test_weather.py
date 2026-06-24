import pytest
from httpx import AsyncClient

pytestmark = pytest.mark.asyncio

async def test_health_check(async_client: AsyncClient):
    response = await async_client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "redis" in data

async def test_swagger_docs(async_client: AsyncClient):
    response = await async_client.get("/docs")
    assert response.status_code == 200
