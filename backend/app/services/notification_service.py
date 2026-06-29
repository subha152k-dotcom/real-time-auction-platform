from uuid import UUID

from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.models.notification import Notification
from app.schemas.notification import NotificationResponse


class NotificationService:

    @staticmethod
    def create_notification(
        db: Session,
        user_id: UUID,
        title: str,
        message: str,
    ):
        
        

        notification = Notification(
            user_id=user_id,
            title=title,
            message=message,
        )

        print(f"Notification created for user: {user_id}")

        db.add(notification)
        db.commit()
        db.refresh(notification)

        return NotificationResponse.model_validate(notification)

    @staticmethod
    def get_my_notifications(
        db: Session,
        user_id: UUID,
    ):

        notifications = db.scalars(
            select(Notification)
            .where(Notification.user_id == user_id)
            .order_by(desc(Notification.created_at))
        ).all()

        return [
            NotificationResponse.model_validate(item)
            for item in notifications
        ]

    @staticmethod
    def mark_as_read(
        db: Session,
        notification_id: UUID,
        user_id: UUID,
    ):

        notification = db.get(
            Notification,
            notification_id,
        )

        if notification is None:
            raise ValueError("Notification not found")

        if notification.user_id != user_id:
            raise ValueError("Access denied")

        notification.is_read = True

        db.commit()
        db.refresh(notification)

        return NotificationResponse.model_validate(notification)