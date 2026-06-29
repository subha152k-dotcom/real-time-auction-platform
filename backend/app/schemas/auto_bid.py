from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class AutoBidCreate(BaseModel):
    auction_id: UUID
    max_bid_amount: float = Field(..., gt=0)


class AutoBidResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    auction_id: UUID
    user_id: UUID
    max_bid_amount: float