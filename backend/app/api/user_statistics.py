from fastapi import APIRouter

from app.api.dependencies import CurrentUserDependency
from app.database.dependencies import DatabaseSession
from app.schemas.user_statistics import UserStatisticsResponse
from app.services.user_statistics_service import UserStatisticsService

router = APIRouter(
    prefix="/user-statistics",
    tags=["User Statistics"],
)


@router.get(
    "",
    response_model=UserStatisticsResponse,
    summary="My Statistics",
)
def my_statistics(
    current_user: CurrentUserDependency,
    db: DatabaseSession,
):

    return UserStatisticsService.get_statistics(
        db=db,
        user_id=current_user.id,
    )