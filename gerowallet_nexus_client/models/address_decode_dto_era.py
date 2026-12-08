from enum import StrEnum


class AddressDecodeDtoEra(StrEnum):
    BYRON = "byron"
    SHELLEY = "shelley"

    def __str__(self) -> str:
        return str(self.value)
