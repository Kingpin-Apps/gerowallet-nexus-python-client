from enum import StrEnum


class MarketDataSundaeSwapV4PoolStateCurveType(StrEnum):
    CONSTANT_SUM = "CONSTANT_SUM"
    STABLESWAP = "STABLESWAP"
    UNSUPPORTED = "UNSUPPORTED"

    def __str__(self) -> str:
        return str(self.value)
