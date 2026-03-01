import pytest

@pytest.mark.asyncio
async def test_register(client):
    payload = {
        "email": "test@example.com",
        "password": "Test1234!",
        "role": "customer"
    }

    response = await client.post("/auth/register", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test@example.com"


@pytest.mark.asyncio
async def test_login(client):
    form_data = {
        "username": "test@example.com",
        "password": "Test1234!",
        "grant_type": "password"
    }

    response = await client.post("/auth/login", data=form_data)

    assert response.status_code == 200
    assert "access_token" in response.json()