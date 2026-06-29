from pydantic import BaseModel


class UserStatisticsResponse(BaseModel):
    total_auctions_created: int
    total_auctions_won: int
    total_bids: int

    success_rate: float

    highest_bid: float
    average_bid: float

    total_amount_spent: float