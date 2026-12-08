from enum import StrEnum


class MarketDataOraclePriceConfidence(StrEnum):
    DEGRADED = "DEGRADED"
    NORMAL = "NORMAL"
    STALE = "STALE"

    def __str__(self) -> str:
        return str(self.value)
