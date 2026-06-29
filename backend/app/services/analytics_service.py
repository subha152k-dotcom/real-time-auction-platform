from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.auction import Auction, AuctionStatus
from app.models.bid import Bid
from app.schemas.analytics import AnalyticsResponse


class AnalyticsService:

    @staticmethod
    def get_dashboard(db: Session) -> AnalyticsResponse:

        total_auctions = db.query(Auction).count()

        active_auctions = (
            db.query(Auction)
            .filter(Auction.status == AuctionStatus.ACTIVE)
            .count()
        )

        completed_auctions = (
            db.query(Auction)
            .filter(Auction.status == AuctionStatus.COMPLETED)
            .count()
        )

        cancelled_auctions = (
            db.query(Auction)
            .filter(Auction.status == AuctionStatus.CANCELLED)
            .count()
        )

        total_bids = db.query(Bid).count()

        highest_auction_value = (
            db.query(func.max(Auction.current_price)).scalar() or 0
        )

        return AnalyticsResponse(
            total_auctions=total_auctions,
            active_auctions=active_auctions,
            completed_auctions=completed_auctions,
            cancelled_auctions=cancelled_auctions,
            total_bids=total_bids,
            highest_auction_value=highest_auction_value,
        )