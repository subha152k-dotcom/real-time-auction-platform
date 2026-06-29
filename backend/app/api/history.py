from fastapi import APIRouter

from app.api.dependencies import CurrentUserDependency
from app.database.dependencies import DatabaseSession
from app.schemas.history import AuctionHistoryResponse
from app.services.history_service import HistoryService

router = APIRouter(
    prefix="/history",
    tags=["Auction History"],
)


@router.get(
    "",
    response_model=AuctionHistoryResponse,
    summary="My Auction History",
)
def my_history(
    current_user: CurrentUserDependency,
    db: DatabaseSession,
):

    return HistoryService.get_history(
        db=db,
        user_id=current_user.id,
    )