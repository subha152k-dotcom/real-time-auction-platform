from uuid import UUID

from sqlalchemy import distinct, func, select
from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.models.bid import Bid
from app.models.winner import Winner
from app.schemas.history import AuctionHistoryResponse


class HistoryService:

    @staticmethod
    def get_history(
        db: Session,
        user_id: UUID,
    ) -> AuctionHistoryResponse:

        created_auctions = db.scalar(
            select(func.count(Auction.id))
            .where(Auction.owner_id == user_id)
        ) or 0

        participated_auctions = db.scalar(
            select(func.count(distinct(Bid.auction_id)))
            .where(Bid.bidder_id == user_id)
        ) or 0

        won_auctions = db.scalar(
            select(func.count(Winner.id))
            .where(Winner.winner_id == user_id)
        ) or 0

        lost_auctions = max(
            participated_auctions - won_auctions,
            0,
        )

        return AuctionHistoryResponse(
            created_auctions=created_auctions,
            participated_auctions=participated_auctions,
            won_auctions=won_auctions,
            lost_auctions=lost_auctions,
        )