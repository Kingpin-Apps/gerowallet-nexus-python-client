from enum import StrEnum


class MarketDataDexOrderClosedBy(StrEnum):
    DEX = "DEX"
    OWNER = "OWNER"

    def __str__(self) -> str:
        return str(self.value)
