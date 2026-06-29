from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.database.dependencies import DatabaseSession
from app.schemas.winner import WinnerResponse
from app.services.winner_service import WinnerService

router = APIRouter(
    prefix="/winner",
    tags=["Winner"],
)


@router.post(
    "/{auction_id}",
    response_model=WinnerResponse,
    summary="Complete Auction",
)
def complete_auction(
    auction_id: UUID,
    db: DatabaseSession,
):
    try:
        return WinnerService.complete_auction(
            db,
            auction_id,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


@router.get(
    "/user/{user_id}",
    response_model=list[WinnerResponse],
    summary="Won Auctions",
)
def won_auctions(
    user_id: UUID,
    db: DatabaseSession,
):
    return WinnerService.get_won_auctions(
        db,
        user_id,
    )