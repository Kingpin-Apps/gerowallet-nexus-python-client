from enum import StrEnum


class MarketDataReferenceStatus(StrEnum):
    AVAILABLE = "AVAILABLE"
    INVALID = "INVALID"
    MISSING = "MISSING"
    STALE = "STALE"
    UNAVAILABLE = "UNAVAILABLE"

    def __str__(self) -> str:
        return str(self.value)
