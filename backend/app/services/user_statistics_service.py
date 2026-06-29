from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.models.bid import Bid
from app.models.winner import Winner
from app.schemas.user_statistics import UserStatisticsResponse


class UserStatisticsService:

    @staticmethod
    def get_statistics(
        db: Session,
        user_id: UUID,
    ):

        total_created = db.scalar(
            select(func.count(Auction.id))
            .where(Auction.owner_id == user_id)
        ) or 0

        total_won = db.scalar(
            select(func.count(Winner.id))
            .where(Winner.winner_id == user_id)
        ) or 0

        total_bids = db.scalar(
            select(func.count(Bid.id))
            .where(Bid.bidder_id == user_id)
        ) or 0

        highest_bid = db.scalar(
            select(func.max(Bid.bid_amount))
            .where(Bid.bidder_id == user_id)
        ) or 0

        average_bid = db.scalar(
            select(func.avg(Bid.bid_amount))
            .where(Bid.bidder_id == user_id)
        ) or 0

        total_spent = db.scalar(
            select(func.sum(Bid.bid_amount))
            .where(Bid.bidder_id == user_id)
        ) or 0

        success_rate = 0

        if total_bids > 0:
            success_rate = (total_won / total_bids) * 100

        return UserStatisticsResponse(
            total_auctions_created=total_created,
            total_auctions_won=total_won,
            total_bids=total_bids,
            success_rate=round(success_rate, 2),
            highest_bid=float(highest_bid),
            average_bid=round(float(average_bid), 2),
            total_amount_spent=float(total_spent),
        )