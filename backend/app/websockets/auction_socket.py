from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.websockets.connection_manager import manager

router = APIRouter()


@router.websocket("/ws/auction/{auction_id}")
async def auction_socket(
    websocket: WebSocket,
    auction_id: str,
):
    await manager.connect(
        auction_id,
        websocket,
    )

    try:

        while True:

            data = await websocket.receive_json()

            await manager.broadcast(
                auction_id,
                data,
            )

    except WebSocketDisconnect:

        manager.disconnect(
            auction_id,
            websocket,
        )