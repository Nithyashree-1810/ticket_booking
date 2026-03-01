import pytest

@pytest.mark.asyncio
async def test_create_event(client):

    # first need a venue
    venue_payload = {
        "name": "Test Venue",
        "location": "Chennai"
    }
    venue = await client.post("/venues/", json=venue_payload)
    venue_id = venue.json()["id"]

    payload = {
        "name": "Music Concert",
        "description": "Live music event",
        "venue_id": venue_id
    }

    response = await client.post("/events/", json=payload)

    assert response.status_code == 200
    assert response.json()["name"] == "Music Concert"


@pytest.mark.asyncio
async def test_get_event(client):

    response = await client.get("/events/1")

    assert response.status_code == 200
    assert "name" in response.json()