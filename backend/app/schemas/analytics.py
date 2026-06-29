from pydantic import BaseModel


class AnalyticsResponse(BaseModel):
    total_auctions: int
    active_auctions: int
    completed_auctions: int
    cancelled_auctions: int
    total_bids: int
    highest_auction_value: float