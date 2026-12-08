from enum import StrEnum


class MarketDataWalletStatusBackfill(StrEnum):
    COMPLETE = "COMPLETE"
    DISABLED = "DISABLED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    NOT_STARTED = "NOT_STARTED"

    def __str__(self) -> str:
        return str(self.value)
