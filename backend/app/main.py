from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.scheduler import router as scheduler_router
from app.core.config import settings
from app.api.dashboard import router as dashboard_router
from app.api.analytics import router as analytics_router
from app.api.auth import router as auth_router
from app.api.auction import router as auction_router
from app.api.auto_bid import router as auto_bid_router
from app.api.bid import router as bid_router
from app.api.notification import router as notification_router
from app.api.search import router as search_router
from app.api.users import router as users_router
from app.api.winner import router as winner_router
from app.api.leaderboard import router as leaderboard_router
from app.api.history import router as history_router
from app.api.user_statistics import router as user_statistics_router
from app.websockets.auction_socket import router as websocket_router
from app.api.timer import router as timer_router
from app.api.bid_statistics import router as bid_statistics_router
from app.api.auction_report import router as auction_report_router
from app.api.export import router as export_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
## Real-Time Auction Platform API

### Features
- JWT Authentication
- Role Based Authorization
- Real-Time Auction
- Live Bidding using WebSockets
- Analytics Dashboard
- PostgreSQL + SQLAlchemy ORM + Alembic
""",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url=f"{settings.API_PREFIX}/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get(
    "/",
    tags=["Root"],
    summary="Root Endpoint",
)
def root():
    return {
        "message": "Welcome to Real-Time Auction Platform API",
        "version": settings.APP_VERSION,
        "status": "Running",
    }


@app.get(
    f"{settings.API_PREFIX}/health",
    tags=["Health"],
    summary="Health Check",
)
def health_check():
    return {
        "application": settings.APP_NAME,
        "status": "Healthy",
        "version": settings.APP_VERSION,
    }

# Authentication
app.include_router(
    auth_router,
    prefix=settings.API_PREFIX,
)

# Users
app.include_router(
    users_router,
    prefix=settings.API_PREFIX,
)

# Auctions
app.include_router(
    auction_router,
    prefix=settings.API_PREFIX,
)

# Search
app.include_router(
    search_router,
    prefix=settings.API_PREFIX,
)

# Bids
app.include_router(
    bid_router,
    prefix=settings.API_PREFIX,
)

# Auto Bid
app.include_router(
    auto_bid_router,
    prefix=settings.API_PREFIX,
)

# Winner
app.include_router(
    winner_router,
    prefix=settings.API_PREFIX,
)

# Notifications
app.include_router(
    notification_router,
    prefix=settings.API_PREFIX,
)

# Analytics
app.include_router(
    analytics_router,
    prefix=settings.API_PREFIX,
)

# WebSocket
app.include_router(
    websocket_router,
)

# Scheduler
app.include_router(
    scheduler_router,
    prefix=settings.API_PREFIX,
)

# Leaderboard
app.include_router(
    leaderboard_router,
    prefix=settings.API_PREFIX,
)
# Dashboard
app.include_router(
    dashboard_router,
    prefix=settings.API_PREFIX,
)

# History
app.include_router(
    history_router,
    prefix=settings.API_PREFIX,
)

# User Statistics
app.include_router(
    user_statistics_router,
    prefix=settings.API_PREFIX,
)

# Auction Timer
app.include_router(
    timer_router,
    prefix=settings.API_PREFIX,
)

# Bid Statistics
app.include_router(
    bid_statistics_router,
    prefix=settings.API_PREFIX,
)

# Auction Report
app.include_router(
    auction_report_router,
    prefix=settings.API_PREFIX,
)

# Export CSV
app.include_router(
    export_router,
    prefix=settings.API_PREFIX,
)

