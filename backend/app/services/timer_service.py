from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.schemas.timer import AuctionTimerResponse


class TimerService:

    @staticmethod
    def get_auction_timer(
        db: Session,
        auction_id: UUID,
    ):

        auction = db.get(Auction, auction_id)

        if auction is None:
            raise ValueError("Auction not found")

        now = datetime.now(timezone.utc)

        if auction.end_time <= now:
            return AuctionTimerResponse(
                auction_id=auction.id,
                status=auction.status.value,
                remaining_days=0,
                remaining_hours=0,
                remaining_minutes=0,
                remaining_seconds=0,
            )

        remaining = auction.end_time - now

        days = remaining.days
        hours, remainder = divmod(remaining.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        return AuctionTimerResponse(
            auction_id=auction.id,
            status=auction.status.value,
            remaining_days=days,
            remaining_hours=hours,
            remaining_minutes=minutes,
            remaining_seconds=seconds,
        )