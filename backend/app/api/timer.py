from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.database.dependencies import DatabaseSession
from app.services.timer_service import TimerService

router = APIRouter(
    prefix="/timer",
    tags=["Auction Timer"],
)


@router.get(
    "/{auction_id}",
    summary="Auction Timer",
)
def get_auction_timer(
    auction_id: UUID,
    db: DatabaseSession,
):
    try:
        return TimerService.get_auction_timer(
            db=db,
            auction_id=auction_id,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )