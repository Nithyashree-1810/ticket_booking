from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.exceptions.custom_exceptions import (
    AppException,
    NotFoundException,
    SeatUnavailableException,
    BookingException,
    PaymentException
)


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(AppException)
    async def app_exception_handler(_, exc: AppException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.message}
        )

    @app.exception_handler(NotFoundException)
    async def not_found_handler(_, exc: NotFoundException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.message}
        )

    @app.exception_handler(SeatUnavailableException)
    async def seat_error_handler(_, exc: SeatUnavailableException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.message}
        )

    @app.exception_handler(BookingException)
    async def booking_error_handler(_, exc: BookingException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.message}
        )

    @app.exception_handler(PaymentException)
    async def payment_error_handler(_, exc: PaymentException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.message}
        )