from enum import StrEnum


class MarketDataWalletStatusSizeClass(StrEnum):
    LARGE = "LARGE"
    STANDARD = "STANDARD"

    def __str__(self) -> str:
        return str(self.value)
