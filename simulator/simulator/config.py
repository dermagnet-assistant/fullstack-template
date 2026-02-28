"""Simulator configuration."""

from pathlib import Path
import yaml

DEFAULT_CONFIG = Path(__file__).parent.parent / "config.yaml"


def load_config(path: Path = DEFAULT_CONFIG) -> dict:
    if path.exists():
        return yaml.safe_load(path.read_text())
    return {
        "api_base": "http://localhost:8000/api/v1",
        "ws_url": "ws://localhost:8000/api/v1/ws/simulator",
        "interval_seconds": 2,
        "devices": [
            {"id": "sensor-01", "type": "temperature_humidity", "params": {}}
        ],
    }
