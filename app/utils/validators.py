import re
from fastapi import HTTPException
from uuid import UUID

class Validators:

    @staticmethod
    def validate_email(email: str):
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(pattern, email):
            raise HTTPException(400, "Invalid email format")

    @staticmethod
    def validate_seat_format(seat_number: str):
        """
        Accepts A1, A2, B10, etc.
        """
        if not re.match(r"^[A-Z][0-9]+$", seat_number):
            raise HTTPException(400, "Invalid seat format")

    @staticmethod
    def validate_uuid(id_str: str):
        try:
            UUID(id_str)
        except:
            raise HTTPException(400, "Invalid UUID")