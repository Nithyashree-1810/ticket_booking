import pytest

@pytest.mark.asyncio
async def test_create_booking(client):

    booking_payload = {
        "user_id": "1",
        "event_id": "1",
        "seat_id": "1",
        "quantity": 1
    }

    response = await client.post("/bookings/", json=booking_payload)

    assert response.status_code == 200
    assert response.json()["quantity"] == 1


@pytest.mark.asyncio
async def test_get_booking(client):

    response = await client.get("/bookings/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1