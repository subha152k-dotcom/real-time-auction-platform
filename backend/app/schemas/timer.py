from uuid import UUID

from pydantic import BaseModel


class AuctionTimerResponse(BaseModel):
    auction_id: UUID
    status: str
    remaining_days: int
    remaining_hours: int
    remaining_minutes: int
    remaining_seconds: int

    model_config = {
        "from_attributes": True,
    }