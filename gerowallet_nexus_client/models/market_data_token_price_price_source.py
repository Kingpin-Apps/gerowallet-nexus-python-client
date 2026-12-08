from enum import StrEnum


class MarketDataTokenPricePriceSource(StrEnum):
    DERIVED = "DERIVED"
    FILL_ACTUAL = "FILL_ACTUAL"
    POOL_STATE = "POOL_STATE"
    SEED = "SEED"

    def __str__(self) -> str:
        return str(self.value)
