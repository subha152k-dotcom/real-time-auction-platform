from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.database.dependencies import DatabaseSession
from app.services.auction_report_service import AuctionReportService

router = APIRouter(
    prefix="/auction-report",
    tags=["Auction Report"],
)


@router.get(
    "/{auction_id}",
    summary="Auction Report",
)
def get_auction_report(
    auction_id: UUID,
    db: DatabaseSession,
):
    try:
        return AuctionReportService.get_report(
            db=db,
            auction_id=auction_id,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )