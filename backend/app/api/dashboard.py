from fastapi import APIRouter

from app.database.dependencies import DatabaseSession
from app.schemas.dashboard import DashboardResponse
from app.services.dashboard_service import DashboardService

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get(
    "",
    response_model=DashboardResponse,
    summary="Advanced Dashboard",
)
def dashboard(
    db: DatabaseSession,
):

    return DashboardService.get_dashboard(
        db=db,
    )