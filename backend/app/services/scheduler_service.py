from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.auction import Auction, AuctionStatus


class SchedulerService:

    @staticmethod
    def update_auction_status(db: Session):

        current_time = datetime.now(timezone.utc)

        auctions = db.scalars(
            select(Auction)
        ).all()

        updated_count = 0

        for auction in auctions:

            if (
                auction.status == AuctionStatus.UPCOMING
                and auction.start_time <= current_time
            ):
                auction.status = AuctionStatus.ACTIVE
                updated_count += 1

            elif (
                auction.status == AuctionStatus.ACTIVE
                and auction.end_time <= current_time
            ):
                auction.status = AuctionStatus.COMPLETED
                updated_count += 1

        db.commit()

        return {
            "message": "Auction Scheduler Executed Successfully",
            "updated_auctions": updated_count,
        }