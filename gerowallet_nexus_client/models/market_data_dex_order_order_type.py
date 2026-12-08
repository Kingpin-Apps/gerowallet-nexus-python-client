from enum import StrEnum


class MarketDataDexOrderOrderType(StrEnum):
    BUY = "BUY"
    SELL = "SELL"

    def __str__(self) -> str:
        return str(self.value)
