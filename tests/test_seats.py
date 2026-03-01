import pytest

@pytest.mark.asyncio
async def test_get_seat(client):
    response = await client.get("/seats/1")
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_get_seats_for_event(client):
    response = await client.get("/events/1/seats")
    assert response.status_code == 200
    assert isinstance(response.json(), list)