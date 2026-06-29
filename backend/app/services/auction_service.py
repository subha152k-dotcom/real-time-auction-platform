from uuid import UUID

from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.schemas.auction import (
    AuctionCreate,
    AuctionResponse,
    AuctionUpdate,
)
from app.utils.pagination import Pagination


class AuctionService:

    @staticmethod
    def create_auction(
        db: Session,
        owner_id: UUID,
        request: AuctionCreate,
    ) -> AuctionResponse:

        auction = Auction(
            owner_id=owner_id,
            title=request.title,
            description=request.description,
            category=request.category,
            starting_price=request.starting_price,
            current_price=request.starting_price,
            start_time=request.start_time,
            end_time=request.end_time,
        )

        db.add(auction)
        db.commit()
        db.refresh(auction)

        return AuctionResponse.model_validate(auction)

    @staticmethod
    def get_all_auctions(
        db: Session,
        page: int,
        limit: int,
    ):

        query = db.query(Auction).order_by(
            Auction.created_at.desc()
        )

        result = Pagination.paginate(
            query=query,
            page=page,
            limit=limit,
        )

        result["data"] = [
            AuctionResponse.model_validate(item)
            for item in result["data"]
        ]

        return result

    @staticmethod
    def get_auction(
        db: Session,
        auction_id: UUID,
    ):

        auction = db.get(Auction, auction_id)

        if auction is None:
            raise ValueError("Auction not found")

        return AuctionResponse.model_validate(auction)

    @staticmethod
    def update_auction(
        db: Session,
        auction_id: UUID,
        request: AuctionUpdate,
    ):

        auction = db.get(Auction, auction_id)

        if auction is None:
            raise ValueError("Auction not found")

        data = request.model_dump(
            exclude_unset=True,
        )

        for key, value in data.items():
            setattr(
                auction,
                key,
                value,
            )

        db.commit()
        db.refresh(auction)

        return AuctionResponse.model_validate(
            auction
        )

    @staticmethod
    def delete_auction(
        db: Session,
        auction_id: UUID,
    ):

        auction = db.get(
            Auction,
            auction_id,
        )

        if auction is None:
            raise ValueError(
                "Auction not found"
            )

        db.delete(auction)
        db.commit()

        return {
            "message": "Auction deleted successfully"
        }