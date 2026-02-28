"""HTTP and WebSocket client for sending data to the backend."""

import json
import logging
from datetime import datetime, timezone

import httpx
import websockets

log = logging.getLogger(__name__)


async def send_http(api_base: str, device_id: str, data: dict) -> None:
    async with httpx.AsyncClient() as client:
        try:
            await client.post(
                f"{api_base}/devices",
                json={"name": device_id, "device_type": "sensor"},
                timeout=5,
            )
        except httpx.HTTPError as e:
            log.warning("HTTP send failed: %s", e)


async def send_ws(ws_url: str, device_id: str, data: dict) -> None:
    try:
        async with websockets.connect(ws_url) as ws:
            msg = {
                "type": "sensor_data",
                "payload": {"device_id": device_id, **data},
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "source": device_id,
            }
            await ws.send(json.dumps(msg))
            log.info("Sent: %s", msg)
    except Exception as e:
        log.warning("WS send failed: %s", e)
