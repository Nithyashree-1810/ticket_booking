class AppException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class NotFoundException(AppException):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, 404)


class SeatUnavailableException(AppException):
    def __init__(self, message: str = "Seat unavailable"):
        super().__init__(message, 400)


class BookingException(AppException):
    def __init__(self, message: str = "Booking error"):
        super().__init__(message, 400)


class PaymentException(AppException):
    def __init__(self, message: str = "Payment failed"):
        super().__init__(message, 400)