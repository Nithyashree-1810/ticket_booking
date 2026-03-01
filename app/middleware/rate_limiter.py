from fastapi import FastAPI, Request, HTTPException
import time

RATE_LIMIT = 5       # 5 requests
WINDOW_SIZE = 10     # per 10 seconds
CLIENTS = {}         # simple in-memory store

def setup_rate_limiter(app: FastAPI):

    @app.middleware("http")
    async def limit_requests(request: Request, call_next):
        client_ip = request.client.host
        now = time.time()

        timestamps = CLIENTS.get(client_ip, [])
        timestamps = [ts for ts in timestamps if now - ts < WINDOW_SIZE]

        if len(timestamps) >= RATE_LIMIT:
            raise HTTPException(429, "Too many requests")

        timestamps.append(now)
        CLIENTS[client_ip] = timestamps

        return await call_next(request)