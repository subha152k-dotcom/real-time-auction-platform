from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.database.dependencies import DatabaseSession
from app.services.bid_statistics_service import BidStatisticsService

router = APIRouter(
    prefix="/bid-statistics",
    tags=["Bid Statistics"],
)


@router.get(
    "/{auction_id}",
    summary="Bid Statistics",
)
def get_bid_statistics(
    auction_id: UUID,
    db: DatabaseSession,
):
    try:
        return BidStatisticsService.get_statistics(
            db=db,
            auction_id=auction_id,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )