from enum import StrEnum


class MarketDataDatumFieldType(StrEnum):
    ADDRESS = "ADDRESS"
    ASSET = "ASSET"
    BYTES = "BYTES"
    INTEGER = "INTEGER"
    RATIONAL = "RATIONAL"

    def __str__(self) -> str:
        return str(self.value)
