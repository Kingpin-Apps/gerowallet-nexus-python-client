from enum import StrEnum


class MarketDataDexOrderStatus(StrEnum):
    CANCELLED = "CANCELLED"
    FILLED = "FILLED"
    OPEN = "OPEN"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
