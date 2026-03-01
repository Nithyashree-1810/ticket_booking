# seat_lock.py
from redis import Redis

# Connect to Redis
redis_client = Redis(host="redis", port=6379, db=0, decode_responses=True)

LOCK_EXPIRY_SECONDS = 120  # lock timeout in seconds

# Lock a seat
def lock_seat(seat_id: str, user_id: str) -> bool:
    return redis_client.set(name=seat_id, value=user_id, nx=True, ex=LOCK_EXPIRY_SECONDS)

# Unlock a seat
def unlock_seat(seat_id: str, user_id: str) -> bool:
    current_user = redis_client.get(seat_id)
    if current_user == user_id:
        redis_client.delete(seat_id)
        return True
    return False

# Check if seat is locked
def is_seat_locked(seat_id: str) -> bool:
    return redis_client.exists(seat_id) == 1