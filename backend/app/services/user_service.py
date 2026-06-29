from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import (
    UserProfileResponse,
    UserUpdateRequest,
)
from app.utils.pagination import Pagination


class UserService:

    @staticmethod
    def get_profile(
        db: Session,
        user_id,
    ):

        user = db.get(User, user_id)

        if user is None:
            raise ValueError("User not found")

        return UserProfileResponse.model_validate(user)

    @staticmethod
    def update_profile(
        db: Session,
        user_id,
        request: UserUpdateRequest,
    ):

        user = db.get(User, user_id)

        if user is None:
            raise ValueError("User not found")

        if request.full_name is not None:
            user.full_name = request.full_name

        if request.email is not None:

            exists = db.scalar(
                select(User).where(
                    User.email == request.email,
                    User.id != user.id,
                )
            )

            if exists:
                raise ValueError("Email already exists")

            user.email = request.email

        db.commit()
        db.refresh(user)

        return UserProfileResponse.model_validate(user)

    @staticmethod
    def get_all_users(
        db: Session,
        page: int,
        limit: int,
    ):

        query = db.query(User).order_by(
            User.created_at.desc()
        )

        result = Pagination.paginate(
            query=query,
            page=page,
            limit=limit,
        )

        result["data"] = [
            UserProfileResponse.model_validate(user)
            for user in result["data"]
        ]

        return result