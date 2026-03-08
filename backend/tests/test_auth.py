"""Auth route tests."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health(client: AsyncClient):
    """Health endpoint should return ok."""
    r = await client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_register(client: AsyncClient):
    """Register should create user and return tokens."""
    r = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@edunation.com",
            "password": "securepass123",
            "full_name": "Test User",
            "role": "student",
        },
    )
    assert r.status_code == 200
    data = r.json()
    assert "access_token" in data
    assert "user" in data
    assert data["user"]["email"] == "test@edunation.com"
    assert data["user"]["role"] == "student"


@pytest.mark.asyncio
async def test_login(client: AsyncClient):
    """Login should return tokens for valid credentials."""
    await client.post(
        "/api/v1/auth/register",
        json={
            "email": "login@edunation.com",
            "password": "securepass123",
            "full_name": "Login User",
            "role": "student",
        },
    )
    r = await client.post(
        "/api/v1/auth/login",
        json={"email": "login@edunation.com", "password": "securepass123"},
    )
    assert r.status_code == 200
    data = r.json()
    assert "access_token" in data
    assert "refresh_token" in data
