from fastapi import APIRouter

from app.database.dependencies import DatabaseSession
from app.schemas.analytics import AnalyticsResponse
from app.services.analytics_service import AnalyticsService

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


@router.get(
    "",
    response_model=AnalyticsResponse,
    summary="Dashboard Analytics",
)
def dashboard(
    db: DatabaseSession,
):
    return AnalyticsService.get_dashboard(db)