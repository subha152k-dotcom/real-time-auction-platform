from pydantic import BaseModel


class AuctionReportResponse(BaseModel):
    auction_title: str
    seller: str
    winner: str
    winning_bid: float
    total_bids: int
    starting_price: float
    current_price: float
    status: str
    duration: str

    model_config = {
        "from_attributes": True,
    }