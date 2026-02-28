"""Base sensor data generator."""

import random
from abc import ABC, abstractmethod


class SensorGenerator(ABC):
    """Base class for sensor data generators."""

    @abstractmethod
    def generate(self) -> dict:
        """Generate one reading."""
        ...

    def add_noise(self, value: float, noise_pct: float = 0.02) -> float:
        return value * (1 + random.uniform(-noise_pct, noise_pct))
