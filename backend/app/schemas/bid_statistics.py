from uuid import UUID

from pydantic import BaseModel


class BidStatisticsResponse(BaseModel):
    auction_id: UUID
    highest_bid: float
    lowest_bid: float
    average_bid: float
    total_bids: int

    model_config = {
        "from_attributes": True,
    }