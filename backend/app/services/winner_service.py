from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.auction import Auction, AuctionStatus
from app.models.bid import Bid
from app.models.winner import Winner
from app.schemas.winner import WinnerResponse


class WinnerService:

    @staticmethod
    def complete_auction(
        db: Session,
        auction_id: UUID,
    ) -> WinnerResponse:

        auction = db.get(Auction, auction_id)

        if auction is None:
            raise ValueError("Auction not found")

        if auction.status == AuctionStatus.COMPLETED:
            raise ValueError("Auction already completed")

        highest_bid = db.scalar(
            select(Bid)
            .where(Bid.auction_id == auction_id)
            .order_by(Bid.bid_amount.desc())
        )

        if highest_bid is None:
            raise ValueError("No bids placed")

        auction.status = AuctionStatus.COMPLETED

        winner = Winner(
            auction_id=auction.id,
            winner_id=highest_bid.bidder_id,
            winning_bid=highest_bid.bid_amount,
        )

        db.add(winner)
        db.commit()
        db.refresh(winner)

        return WinnerResponse.model_validate(winner)

    @staticmethod
    def get_won_auctions(
        db: Session,
        user_id: UUID,
    ):

        winners = db.scalars(
            select(Winner)
            .where(Winner.winner_id == user_id)
        ).all()

        return [
            WinnerResponse.model_validate(item)
            for item in winners
        ]