from uuid import UUID

from fastapi import APIRouter, HTTPException, Query, status

from app.database.dependencies import DatabaseSession
from app.schemas.auction import (
    AuctionCreate,
    AuctionResponse,
    AuctionUpdate,
)
from app.services.auction_service import AuctionService
from app.api.dependencies import CurrentUserDependency

router = APIRouter(
    prefix="/auctions",
    tags=["Auctions"],
)


@router.post(
    "",
    response_model=AuctionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Auction",
)
def create_auction(
    request: AuctionCreate,
    db: DatabaseSession,
    current_user: CurrentUserDependency,
):
    try:
        
        owner_id = current_user.id

        return AuctionService.create_auction(
            db=db,
            owner_id=owner_id,
            request=request,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


@router.get(
    "",
    summary="Get All Auctions",
)
def get_all_auctions(
    db: DatabaseSession,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
):
    return AuctionService.get_all_auctions(
        db=db,
        page=page,
        limit=limit,
    )


@router.get(
    "/{auction_id}",
    response_model=AuctionResponse,
    summary="Get Auction By ID",
)
def get_auction(
    auction_id: UUID,
    db: DatabaseSession,
):
    try:
        return AuctionService.get_auction(
            db,
            auction_id,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )


@router.put(
    "/{auction_id}",
    response_model=AuctionResponse,
    summary="Update Auction",
)
def update_auction(
    auction_id: UUID,
    request: AuctionUpdate,
    db: DatabaseSession,
):
    try:
        return AuctionService.update_auction(
            db,
            auction_id,
            request,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )


@router.delete(
    "/{auction_id}",
    summary="Delete Auction",
)
def delete_auction(
    auction_id: UUID,
    db: DatabaseSession,
):
    try:
        return AuctionService.delete_auction(
            db,
            auction_id,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )