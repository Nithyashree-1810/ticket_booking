import pytest

@pytest.mark.asyncio
async def test_create_payment(client):

    payload = {
        "booking_id": "1",
        "amount": 499.00,
        "status": "completed"
    }

    response = await client.post("/payments/", json=payload)

    assert response.status_code == 200
    assert response.json()["amount"] == 499.00


@pytest.mark.asyncio
async def test_get_payment(client):

    response = await client.get("/payments/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1