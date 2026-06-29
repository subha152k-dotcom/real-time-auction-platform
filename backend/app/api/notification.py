from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.api.dependencies import CurrentUserDependency
from app.database.dependencies import DatabaseSession
from app.schemas.notification import NotificationResponse
from app.services.notification_service import NotificationService

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"],
)


@router.get(
    "",
    response_model=list[NotificationResponse],
    summary="My Notifications",
)
def my_notifications(
    current_user: CurrentUserDependency,
    db: DatabaseSession,
):

    return NotificationService.get_my_notifications(
        db=db,
        user_id=current_user.id,
    )


@router.put(
    "/{notification_id}/read",
    response_model=NotificationResponse,
    summary="Mark Notification As Read",
)
def mark_notification_read(
    notification_id: UUID,
    current_user: CurrentUserDependency,
    db: DatabaseSession,
):
    try:

        return NotificationService.mark_as_read(
            db=db,
            notification_id=notification_id,
            user_id=current_user.id,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error),
        )