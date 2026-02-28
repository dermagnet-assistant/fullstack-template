"""Example temperature & humidity generator."""

from simulator.generators.base import SensorGenerator


class TemperatureHumidityGenerator(SensorGenerator):
    def __init__(self, temp_base: float = 22.0, humidity_base: float = 55.0):
        self.temp_base = temp_base
        self.humidity_base = humidity_base

    def generate(self) -> dict:
        return {
            "temperature": round(self.add_noise(self.temp_base, 0.03), 1),
            "humidity": round(self.add_noise(self.humidity_base, 0.05), 1),
        }
