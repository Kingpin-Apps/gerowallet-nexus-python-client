from enum import StrEnum


class MarketDataDexOrderExecutionType(StrEnum):
    LIMIT = "LIMIT"
    MARKET = "MARKET"
    OCO = "OCO"
    STOP_LOSS = "STOP_LOSS"

    def __str__(self) -> str:
        return str(self.value)
