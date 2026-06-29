from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.auction import Auction, AuctionStatus
from app.models.bid import Bid
from app.models.user import User
from app.schemas.dashboard import DashboardResponse


class DashboardService:

    @staticmethod
    def get_dashboard(db: Session):

        total_auctions = db.scalar(
            select(func.count(Auction.id))
        ) or 0

        active_auctions = db.scalar(
            select(func.count(Auction.id)).where(
                Auction.status == AuctionStatus.ACTIVE
            )
        ) or 0

        completed_auctions = db.scalar(
            select(func.count(Auction.id)).where(
                Auction.status == AuctionStatus.COMPLETED
            )
        ) or 0

        cancelled_auctions = db.scalar(
            select(func.count(Auction.id)).where(
                Auction.status == AuctionStatus.CANCELLED
            )
        ) or 0

        total_bids = db.scalar(
            select(func.count(Bid.id))
        ) or 0

        average_bid = db.scalar(
            select(func.avg(Bid.bid_amount))
        ) or 0

        total_revenue = db.scalar(
            select(func.sum(Auction.current_price)).where(
                Auction.status == AuctionStatus.COMPLETED
            )
        ) or 0

        highest_auction = db.execute(
            select(Auction)
            .order_by(Auction.current_price.desc())
            .limit(1)
        ).scalar_one_or_none()

        top_bidder = db.execute(
            select(
                User.full_name,
                func.count(Bid.id).label("count"),
            )
            .join(Bid, Bid.bidder_id == User.id)
            .group_by(User.full_name)
            .order_by(func.count(Bid.id).desc())
            .limit(1)
        ).first()

        top_seller = db.execute(
            select(
                User.full_name,
                func.count(Auction.id).label("count"),
            )
            .join(Auction, Auction.owner_id == User.id)
            .group_by(User.full_name)
            .order_by(func.count(Auction.id).desc())
            .limit(1)
        ).first()

        return DashboardResponse(
            total_auctions=total_auctions,
            active_auctions=active_auctions,
            completed_auctions=completed_auctions,
            cancelled_auctions=cancelled_auctions,
            total_bids=total_bids,
            average_bid=round(float(average_bid), 2),
            total_revenue=round(float(total_revenue), 2),
            highest_selling_auction=highest_auction.title if highest_auction else None,
            highest_bid_amount=highest_auction.current_price if highest_auction else 0,
            top_bidder=top_bidder[0] if top_bidder else None,
            top_seller=top_seller[0] if top_seller else None,
        )