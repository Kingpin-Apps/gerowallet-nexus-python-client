from enum import StrEnum


class MarketDataWalletBackfillStateBackfill(StrEnum):
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"

    def __str__(self) -> str:
        return str(self.value)
