from collections import defaultdict
from fastapi import WebSocket


class ConnectionManager:

    def __init__(self):
        self.active_connections: dict[str, list[WebSocket]] = defaultdict(list)

    async def connect(
        self,
        auction_id: str,
        websocket: WebSocket,
    ):
        await websocket.accept()
        self.active_connections[auction_id].append(websocket)

    def disconnect(
        self,
        auction_id: str,
        websocket: WebSocket,
    ):
        if auction_id in self.active_connections:
            if websocket in self.active_connections[auction_id]:
                self.active_connections[auction_id].remove(websocket)

            if not self.active_connections[auction_id]:
                del self.active_connections[auction_id]

    async def send_personal_message(
        self,
        message: dict,
        websocket: WebSocket,
    ):
        await websocket.send_json(message)

    async def broadcast(
        self,
        auction_id: str,
        message: dict,
    ):
        if auction_id not in self.active_connections:
            return

        disconnected = []

        for connection in self.active_connections[auction_id]:
            try:
                await connection.send_json(message)
            except Exception:
                disconnected.append(connection)

        for connection in disconnected:
            self.disconnect(
                auction_id,
                connection,
            )


manager = ConnectionManager()