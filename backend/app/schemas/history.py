from pydantic import BaseModel


class AuctionHistoryResponse(BaseModel):
    created_auctions: int
    participated_auctions: int
    won_auctions: int
    lost_auctions: int