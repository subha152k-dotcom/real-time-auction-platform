from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from app.api.dependencies import CurrentUserDependency
from app.database.dependencies import DatabaseSession
from app.schemas.bid import (
    BidCreate,
    BidHistoryResponse,
    BidResponse,
)
from app.services.bid_service import BidService

router = APIRouter(
    prefix="/bids",
    tags=["Bids"],
)


@router.post(
    "",
    response_model=BidResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Place Bid",
)
def place_bid(
    request: BidCreate,
    db: DatabaseSession,
    current_user: CurrentUserDependency,
):
    try:
        bidder_id = current_user.id

        return BidService.place_bid(
            db=db,
            bidder_id=bidder_id,
            request=request,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


@router.get(
    "/{auction_id}",
    response_model=list[BidHistoryResponse],
    summary="Bid History",
)
def bid_history(
    auction_id: UUID,
    db: DatabaseSession,
):
    return BidService.get_bid_history(
        db,
        auction_id,
    )