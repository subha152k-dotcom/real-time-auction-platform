from fastapi import APIRouter, HTTPException

from app.api.dependencies import (
    AdminUserDependency,
    CurrentUserDependency,
)
from app.database.dependencies import DatabaseSession
from app.schemas.user import (
    UserProfileResponse,
    UserUpdateRequest,
)
from app.services.user_service import UserService
from fastapi import APIRouter, HTTPException, Query


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get(
    "/me",
    response_model=UserProfileResponse,
)
def my_profile(
    current_user: CurrentUserDependency,
    db: DatabaseSession,
):
    try:
        return UserService.get_profile(
            db,
            current_user.id,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )


@router.put(
    "/me",
    response_model=UserProfileResponse,
)
def update_profile(
    request: UserUpdateRequest,
    current_user: CurrentUserDependency,
    db: DatabaseSession,
):
    try:
        return UserService.update_profile(
            db,
            current_user.id,
            request,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

@router.get(
    "",
)
def all_users(
    admin: AdminUserDependency,
    db: DatabaseSession,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
):
    return UserService.get_all_users(
        db=db,
        page=page,
        limit=limit,
    )