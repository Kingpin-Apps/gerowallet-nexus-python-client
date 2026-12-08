from enum import StrEnum


class MarketDataSwapHistoryPriceBasis(StrEnum):
    ADA_PAIR = "ADA_PAIR"
    T2T_DERIVED = "T2T_DERIVED"

    def __str__(self) -> str:
        return str(self.value)
