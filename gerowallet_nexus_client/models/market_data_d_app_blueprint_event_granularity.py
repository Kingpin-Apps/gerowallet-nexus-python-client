from enum import StrEnum


class MarketDataDAppBlueprintEventGranularity(StrEnum):
    TRANSACTION = "TRANSACTION"
    UTXO = "UTXO"

    def __str__(self) -> str:
        return str(self.value)
