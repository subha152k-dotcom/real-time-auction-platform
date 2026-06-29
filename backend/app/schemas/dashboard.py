from pydantic import BaseModel


class DashboardResponse(BaseModel):
    total_auctions: int
    active_auctions: int
    completed_auctions: int
    cancelled_auctions: int

    total_bids: int
    average_bid: float

    total_revenue: float

    highest_selling_auction: str | None
    highest_bid_amount: float

    top_bidder: str | None
    top_seller: str | None