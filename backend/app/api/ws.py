"""WebSocket endpoint for real-time sensor data broadcast."""

import asyncio
import json
from datetime import datetime, timezone

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()

# Simple in-memory connection manager
_connections: dict[str, WebSocket] = {}


@router.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    await websocket.accept()
    _connections[client_id] = websocket
    try:
        while True:
            data = await websocket.receive_text()
            msg = json.loads(data)
            # Broadcast sensor_data to all other clients
            if msg.get("type") == "sensor_data":
                msg["timestamp"] = datetime.now(timezone.utc).isoformat()
                await broadcast(json.dumps(msg), exclude=client_id)
    except WebSocketDisconnect:
        _connections.pop(client_id, None)


async def broadcast(message: str, exclude: str | None = None) -> None:
    tasks = []
    for cid, ws in list(_connections.items()):
        if cid != exclude:
            tasks.append(ws.send_text(message))
    if tasks:
        await asyncio.gather(*tasks, return_exceptions=True)
