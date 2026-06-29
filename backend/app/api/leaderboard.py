from fastapi import APIRouter

from app.database.dependencies import DatabaseSession
from app.schemas.leaderboard import LeaderboardResponse
from app.services.leaderboard_service import LeaderboardService
from fastapi import APIRouter, Query

router = APIRouter(
    prefix="/leaderboard",
    tags=["Leaderboard"],
)


@router.get(
    "",
    summary="Top Auctions Leaderboard",
)
def leaderboard(
    db: DatabaseSession,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
):

    return LeaderboardService.get_leaderboard(
        db=db,
        page=page,
        limit=limit,
    )