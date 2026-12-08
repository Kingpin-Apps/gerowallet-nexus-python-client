from enum import StrEnum


class MarketDataWalletTradePair(StrEnum):
    ADA = "ADA"
    TOKEN = "TOKEN"

    def __str__(self) -> str:
        return str(self.value)
