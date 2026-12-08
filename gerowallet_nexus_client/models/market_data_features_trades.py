from enum import StrEnum


class MarketDataFeaturesTrades(StrEnum):
    AVAILABLE = "AVAILABLE"
    NOT_AVAILABLE = "NOT_AVAILABLE"
    PREPARING = "PREPARING"

    def __str__(self) -> str:
        return str(self.value)
