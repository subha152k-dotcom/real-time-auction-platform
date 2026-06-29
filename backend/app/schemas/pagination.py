from typing import Any

from pydantic import BaseModel


class PaginationResponse(BaseModel):
    page: int
    limit: int
    total_records: int
    total_pages: int
    data: list[Any]