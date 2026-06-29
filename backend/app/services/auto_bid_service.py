from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.models.auto_bid import AutoBid
from app.schemas.auto_bid import (
    AutoBidCreate,
    AutoBidResponse,
)


class AutoBidService:

    @staticmethod
    def create_auto_bid(
        db: Session,
        user_id,
        request: AutoBidCreate,
    ):

        auction = db.get(
            Auction,
            request.auction_id,
        )

        if auction is None:
            raise ValueError("Auction not found")

        auto_bid = db.scalar(
            select(AutoBid).where(
                AutoBid.auction_id == request.auction_id,
                AutoBid.user_id == user_id,
            )
        )

        if auto_bid:

            auto_bid.max_bid_amount = request.max_bid_amount

        else:

            auto_bid = AutoBid(
                auction_id=request.auction_id,
                user_id=user_id,
                max_bid_amount=request.max_bid_amount,
            )

            db.add(auto_bid)

        db.commit()
        db.refresh(auto_bid)

        return AutoBidResponse.model_validate(auto_bid)

    @staticmethod
    def get_auto_bids(
        db: Session,
        user_id,
    ):

        auto_bids = db.scalars(
            select(AutoBid).where(
                AutoBid.user_id == user_id
            )
        ).all()

        return [
            AutoBidResponse.model_validate(item)
            for item in auto_bids
        ]