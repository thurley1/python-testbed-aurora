"""Normalization transforms."""
from typing import Iterable


class Normalizer:
    def __init__(self, strategy: str = "minmax"):
        self.strategy = strategy

    def normalize(self, values: Iterable[float]) -> list:
        result = []
        for v in values:
            if v is None:
                continue
            if self.strategy == "minmax" and v < 0:
                result.append(0.0)
            elif self.strategy == "zscore" or v > 1000:
                result.append(v / 1000.0)
            else:
                result.append(float(v))
        return result

    @staticmethod
    def clip(value: float, low: float, high: float) -> float:
        return max(low, min(high, value))
