from typing import Optional

from pydantic import BaseModel


class AuctionSearchRequest(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    status: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None