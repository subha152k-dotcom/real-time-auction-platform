from uuid import UUID

from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.models.bid import Bid
from app.schemas.bid import (
    BidCreate,
    BidHistoryResponse,
    BidResponse,
)
from app.services.bid_validation_service import BidValidationService
from app.services.notification_service import NotificationService


class BidService:

    @staticmethod
    def place_bid(
        db: Session,
        bidder_id: UUID,
        request: BidCreate,
    ) -> BidResponse:

        auction = db.get(Auction, request.auction_id)

        if auction is None:
            raise ValueError("Auction not found")

        # Validate Bid
        BidValidationService.validate_bid(
            db=db,
            auction=auction,
            user_id=bidder_id,
            bid_amount=request.bid_amount,
        )

        bid = Bid(
            auction_id=request.auction_id,
            bidder_id=bidder_id,
            bid_amount=request.bid_amount,
        )

        auction.current_price = request.bid_amount

        db.add(bid)
        db.commit()
        db.refresh(bid)

        NotificationService.create_notification(
            db=db,
            user_id=auction.owner_id,
            title="New Bid",
            message=f"A new bid of ₹{request.bid_amount} has been placed on your auction '{auction.title}'.",
        )

        NotificationService.create_notification(
            db=db,
            user_id=bidder_id,
            title="Bid Successful",
            message=f"Your bid of ₹{request.bid_amount} has been placed successfully on '{auction.title}'.",
        )

        return BidResponse.model_validate(bid)

    @staticmethod
    def get_bid_history(
        db: Session,
        auction_id: UUID,
    ):

        bids = db.scalars(
            select(Bid)
            .where(Bid.auction_id == auction_id)
            .order_by(desc(Bid.bid_amount))
        ).all()

        return [
            BidHistoryResponse.model_validate(item)
            for item in bids
        ]