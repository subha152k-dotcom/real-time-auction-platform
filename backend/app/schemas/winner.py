from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class WinnerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    auction_id: UUID
    winner_id: UUID
    winning_bid: float
    completed_at: datetime


class WonAuctionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    auction_id: UUID
    winner_id: UUID
    winning_bid: float
    completed_at: datetime