from pydantic import BaseModel
from typing import List, Any

class PaginatedResponse(BaseModel):
    total: int
    page: int
    size: int
    items: List[Any]