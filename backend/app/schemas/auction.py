from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.models.auction import AuctionStatus


class AuctionCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=150)
    description: str = Field(..., min_length=10)
    category: str = Field(..., min_length=2, max_length=100)
    starting_price: float = Field(..., gt=0)
    start_time: datetime
    end_time: datetime


class AuctionUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=150)
    description: str | None = None
    category: str | None = None
    starting_price: float | None = Field(default=None, gt=0)
    start_time: datetime | None = None
    end_time: datetime | None = None
    status: AuctionStatus | None = None


class AuctionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    owner_id: UUID
    title: str
    description: str
    category: str
    starting_price: float
    current_price: float
    start_time: datetime
    end_time: datetime
    status: AuctionStatus
    created_at: datetime
    updated_at: datetime


class AuctionSearch(BaseModel):
    title: str | None = None
    category: str | None = None
    status: AuctionStatus | None = None
    min_price: float | None = None
    max_price: float | None = None