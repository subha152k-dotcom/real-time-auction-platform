from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.auction import Auction, AuctionStatus
from app.models.bid import Bid


class BidValidationService:

    @staticmethod
    def validate_bid(
        db: Session,
        auction: Auction,
        user_id,
        bid_amount: float,
    ):

        # Auction must be active
        if auction.status != AuctionStatus.ACTIVE:
            raise HTTPException(
                status_code=400,
                detail="Auction is not active.",
            )

        # Seller cannot bid
        if auction.owner_id == user_id:
            raise HTTPException(
                status_code=400,
                detail="Seller cannot place bid on own auction.",
            )

        # Bid must be greater than starting price
        if bid_amount <= auction.starting_price:
            raise HTTPException(
                status_code=400,
                detail="Bid must be greater than starting price.",
            )

        highest_bid = db.scalar(
            select(func.max(Bid.bid_amount))
            .where(Bid.auction_id == auction.id)
        )

        if highest_bid and bid_amount <= highest_bid:
            raise HTTPException(
                status_code=400,
                detail=f"Bid must be greater than current highest bid ({highest_bid}).",
            )

        return True