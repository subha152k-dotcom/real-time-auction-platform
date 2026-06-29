from pydantic import BaseModel


class LeaderboardResponse(BaseModel):
    auction_title: str
    highest_bid: float
    total_bids: int
    winner: str | None