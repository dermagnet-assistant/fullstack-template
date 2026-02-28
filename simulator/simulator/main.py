"""Simulator entry point."""

import asyncio
import logging

from simulator.client import send_ws
from simulator.config import load_config
from simulator.generators.example import TemperatureHumidityGenerator

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger(__name__)


async def run() -> None:
    config = load_config()
    interval = config.get("interval_seconds", 2)
    ws_url = config.get("ws_url", "ws://localhost:8000/api/v1/ws/simulator")

    generators = {}
    for dev in config.get("devices", []):
        generators[dev["id"]] = TemperatureHumidityGenerator()

    log.info("Simulator started — %d device(s), interval=%ds", len(generators), interval)

    while True:
        for device_id, gen in generators.items():
            data = gen.generate()
            log.info("[%s] %s", device_id, data)
            try:
                await send_ws(ws_url, device_id, data)
            except Exception as e:
                log.warning("Send failed: %s", e)
        await asyncio.sleep(interval)


def main() -> None:
    try:
        asyncio.run(run())
    except KeyboardInterrupt:
        log.info("Simulator stopped.")


if __name__ == "__main__":
    main()
