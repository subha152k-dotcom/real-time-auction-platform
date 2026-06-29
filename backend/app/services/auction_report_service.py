from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.models.bid import Bid
from app.models.user import User
from app.models.winner import Winner
from app.schemas.auction_report import AuctionReportResponse


class AuctionReportService:

    @staticmethod
    def get_report(
        db: Session,
        auction_id: UUID,
    ):

        auction = db.get(Auction, auction_id)

        if auction is None:
            raise ValueError("Auction not found")

        seller = db.get(User, auction.owner_id)

        winner = db.scalars(
            select(Winner)
            .where(Winner.auction_id == auction_id)
        ).first()

        seller_name = "Unknown"
        if seller:
            seller_name = seller.full_name

        winner_name = "No Winner"
        winning_bid = 0

        if winner:

            winner_user = db.get(User, winner.winner_id)

            if winner_user:
                winner_name = winner_user.full_name

            winning_bid = winner.winning_bid

        total_bids = db.scalar(
            select(func.count(Bid.id))
            .where(Bid.auction_id == auction_id)
        ) or 0

        duration = auction.end_time - auction.start_time

        total_seconds = int(duration.total_seconds())

        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60

        return AuctionReportResponse(
            auction_title=auction.title,
            seller=seller_name,
            winner=winner_name,
            winning_bid=winning_bid,
            total_bids=total_bids,
            starting_price=auction.starting_price,
            current_price=auction.current_price,
            status=auction.status.value,
            duration=f"{hours} Hours {minutes} Minutes",
        )