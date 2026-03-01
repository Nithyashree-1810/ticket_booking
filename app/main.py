from fastapi import FastAPI
from app.api.router import api_router
from app.middleware.cors import setup_cors
from app.middleware.logging_middleware import setup_logging
from app.middleware.rate_limiter import setup_rate_limiter
from app.exceptions.exception_handlers import register_exception_handlers
import os


def create_application() -> FastAPI:
    app = FastAPI(
        title="Ticket Booking API",
        version="1.0.0",
        description="Event Ticket Booking & Management Platform"
    )

    '''TESTING = os.getenv("TESTING", "").lower() == "true"
    if not TESTING:'''
    setup_cors(app)
    setup_logging(app)
    setup_rate_limiter(app)
    register_exception_handlers(app)
    app.include_router(api_router)

    return app

app = create_application()