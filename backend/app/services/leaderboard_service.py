from sqlalchemy import desc, func, select
from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.models.bid import Bid
from app.models.user import User
from app.models.winner import Winner
from app.schemas.leaderboard import LeaderboardResponse


class LeaderboardService:

    @staticmethod
    def get_leaderboard(
        db: Session,
        page: int,
        limit: int,
    ):

        query = (
            select(
                Auction.title,
                Auction.current_price,
                func.count(Bid.id).label("total_bids"),
                User.full_name,
            )
            .outerjoin(Bid, Bid.auction_id == Auction.id)
            .outerjoin(Winner, Winner.auction_id == Auction.id)
            .outerjoin(User, User.id == Winner.winner_id)
            .group_by(
                Auction.id,
                Auction.title,
                Auction.current_price,
                User.full_name,
            )
            .order_by(desc(Auction.current_price))
        )

        all_results = db.execute(query).all()

        total_records = len(all_results)
        total_pages = (
            (total_records + limit - 1) // limit
            if limit > 0
            else 1
        )

        start = (page - 1) * limit
        end = start + limit

        results = all_results[start:end]

        data = []

        for row in results:

            data.append(
                LeaderboardResponse(
                    auction_title=row.title,
                    highest_bid=row.current_price,
                    total_bids=row.total_bids,
                    winner=row.full_name,
                )
            )

        return {
            "page": page,
            "limit": limit,
            "total_records": total_records,
            "total_pages": total_pages,
            "data": data,
        }