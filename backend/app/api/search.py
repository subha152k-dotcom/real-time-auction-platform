from fastapi import APIRouter

from app.database.dependencies import DatabaseSession
from app.schemas.auction import AuctionResponse
from app.schemas.search import AuctionSearchRequest
from app.services.search_service import SearchService

router = APIRouter(
    prefix="/search",
    tags=["Search"],
)


@router.post(
    "/auctions",
    response_model=list[AuctionResponse],
    summary="Search Auctions",
)
def search_auctions(
    request: AuctionSearchRequest,
    db: DatabaseSession,
):
    return SearchService.search_auctions(
        db,
        request,
    )