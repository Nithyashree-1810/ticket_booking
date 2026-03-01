import redis
import os

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)

def lock_seat(seat_id: str, timeout: int = 60) -> bool:
    """
    Lock a seat for a user for a limited time (default 60 seconds).
    Returns True if lock acquired, False if seat already locked.
    """
    return redis_client.set(name=f"seat:{seat_id}", value="locked", nx=True, ex=timeout)

def unlock_seat(seat_id: str):
    redis_client.delete(f"seat:{seat_id}")

def is_seat_locked(seat_id: str) -> bool:
    return redis_client.exists(f"seat:{seat_id}") == 1