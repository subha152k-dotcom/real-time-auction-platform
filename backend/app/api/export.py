from fastapi import APIRouter
from fastapi.responses import FileResponse

from app.database.dependencies import DatabaseSession
from app.services.export_service import ExportService

router = APIRouter(
    prefix="/export",
    tags=["Export CSV"],
)


@router.get(
    "/auctions",
    summary="Export Auctions CSV",
)
def export_auctions(
    db: DatabaseSession,
):

    file_path = ExportService.export_auctions(db)

    return FileResponse(
        path=file_path,
        filename="auctions.csv",
        media_type="text/csv",
    )


@router.get(
    "/users",
    summary="Export Users CSV",
)
def export_users(
    db: DatabaseSession,
):

    file_path = ExportService.export_users(db)

    return FileResponse(
        path=file_path,
        filename="users.csv",
        media_type="text/csv",
    )


@router.get(
    "/winners",
    summary="Export Winners CSV",
)
def export_winners(
    db: DatabaseSession,
):

    file_path = ExportService.export_winners(db)

    return FileResponse(
        path=file_path,
        filename="winners.csv",
        media_type="text/csv",
    )