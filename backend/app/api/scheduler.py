from fastapi import APIRouter

from app.database.dependencies import DatabaseSession
from app.services.scheduler_service import SchedulerService

router = APIRouter(
    prefix="/scheduler",
    tags=["Scheduler"],
)


@router.post(
    "/run",
    summary="Run Auction Scheduler",
)
def run_scheduler(
    db: DatabaseSession,
):

    return SchedulerService.update_auction_status(
        db=db,
    )