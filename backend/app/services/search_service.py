from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.auction import AuctionStatus
from app.models.auction import Auction
from app.schemas.auction import AuctionResponse
from app.schemas.search import AuctionSearchRequest


class SearchService:

    @staticmethod
    def search_auctions(
        db: Session,
        request: AuctionSearchRequest,
    ):

        query = select(Auction)

        if request.title:
            query = query.where(
                Auction.title.ilike(f"%{request.title}%")
            )

        if request.category:
            query = query.where(
                Auction.category == request.category
            )

        if request.status:
          query = query.where(
        Auction.status == AuctionStatus(request.status.upper())
    )

        if request.min_price is not None:
            query = query.where(
                Auction.current_price >= request.min_price
            )

        if request.max_price is not None:
            query = query.where(
                Auction.current_price <= request.max_price
            )

        auctions = db.scalars(query).all()

        return [
            AuctionResponse.model_validate(item)
            for item in auctions
        ]