from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.models.bid import Bid
from app.schemas.bid_statistics import BidStatisticsResponse


class BidStatisticsService:

    @staticmethod
    def get_statistics(
        db: Session,
        auction_id: UUID,
    ):

        auction = db.get(Auction, auction_id)

        if auction is None:
            raise ValueError("Auction not found")

        stats = db.execute(
            select(
                func.max(Bid.bid_amount),
                func.min(Bid.bid_amount),
                func.avg(Bid.bid_amount),
                func.count(Bid.id),
            ).where(Bid.auction_id == auction_id)
        ).one()

        highest_bid = stats[0] or 0
        lowest_bid = stats[1] or 0
        average_bid = float(stats[2] or 0)
        total_bids = stats[3] or 0

        return BidStatisticsResponse(
            auction_id=auction_id,
            highest_bid=highest_bid,
            lowest_bid=lowest_bid,
            average_bid=round(average_bid, 2),
            total_bids=total_bids,
        )