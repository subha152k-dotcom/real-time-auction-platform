from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import CurrentUserDependency
from app.database.dependencies import DatabaseSession
from app.schemas.auto_bid import (
    AutoBidCreate,
    AutoBidResponse,
)
from app.services.auto_bid_service import AutoBidService

router = APIRouter(
    prefix="/auto-bids",
    tags=["Auto Bid"],
)


@router.post(
    "",
    response_model=AutoBidResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Auto Bid",
)
def create_auto_bid(
    request: AutoBidCreate,
    current_user: CurrentUserDependency,
    db: DatabaseSession,
):
    try:

        return AutoBidService.create_auto_bid(
            db=db,
            user_id=current_user.id,
            request=request,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


@router.get(
    "",
    response_model=list[AutoBidResponse],
    summary="My Auto Bids",
)
def my_auto_bids(
    current_user: CurrentUserDependency,
    db: DatabaseSession,
):

    return AutoBidService.get_auto_bids(
        db=db,
        user_id=current_user.id,
    )