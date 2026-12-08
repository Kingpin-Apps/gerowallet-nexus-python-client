from enum import StrEnum


class MarketDataWalletTradeKind(StrEnum):
    DIRECT_SWAP = "DIRECT_SWAP"
    LAUNCHPAD = "LAUNCHPAD"
    ORDER_FILL = "ORDER_FILL"

    def __str__(self) -> str:
        return str(self.value)
