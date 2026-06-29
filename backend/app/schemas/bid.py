from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class BidCreate(BaseModel):
    auction_id: UUID
    bid_amount: float = Field(..., gt=0)


class BidResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    auction_id: UUID
    bidder_id: UUID
    bid_amount: float
    created_at: datetime


class BidHistoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    bidder_id: UUID
    bid_amount: float
    created_at: datetime


class HighestBidResponse(BaseModel):
    auction_id: UUID
    highest_bid: float
    bidder_id: UUID