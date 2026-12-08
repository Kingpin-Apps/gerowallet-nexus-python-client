from enum import StrEnum


class MarketDataScanMode(StrEnum):
    FULL = "FULL"
    WINDOWED = "WINDOWED"

    def __str__(self) -> str:
        return str(self.value)
