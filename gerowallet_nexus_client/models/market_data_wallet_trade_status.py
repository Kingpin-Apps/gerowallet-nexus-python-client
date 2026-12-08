from enum import StrEnum


class MarketDataWalletTradeStatus(StrEnum):
    EXECUTED = "EXECUTED"

    def __str__(self) -> str:
        return str(self.value)
