from sqlalchemy.orm import Session

from app.models.auction import Auction
from app.models.user import User
from app.models.winner import Winner
from app.utils.csv_export import CSVExport


class ExportService:

    @staticmethod
    def export_auctions(db: Session):

        auctions = db.query(Auction).all()

        rows = []

        for auction in auctions:
            rows.append([
                str(auction.id),
                auction.title,
                auction.category,
                str(auction.owner_id),
                auction.starting_price,
                auction.current_price,
                auction.status.value,
                auction.created_at,
            ])

        return CSVExport.write_csv(
            "auctions.csv",
            [
                "Auction ID",
                "Title",
                "Category",
                "Seller ID",
                "Starting Price",
                "Current Price",
                "Status",
                "Created At",
            ],
            rows,
        )

    @staticmethod
    def export_users(db: Session):

        users = db.query(User).all()

        rows = []

        for user in users:
            rows.append([
                str(user.id),
                user.full_name,
                user.email,
                user.role.value,
                user.created_at,
            ])

        return CSVExport.write_csv(
            "users.csv",
            [
                "User ID",
                "Full Name",
                "Email",
                "Role",
                "Created At",
            ],
            rows,
        )

    @staticmethod
    def export_winners(db: Session):

        winners = db.query(Winner).all()

        rows = []

        for winner in winners:
            rows.append([
                str(winner.auction_id),
                str(winner.winner_id),
                winner.winning_bid,
                winner.completed_at,
            ])

        return CSVExport.write_csv(
            "winners.csv",
            [
                "Auction ID",
                "Winner ID",
                "Winning Bid",
                "Completed At",
            ],
            rows,
        )