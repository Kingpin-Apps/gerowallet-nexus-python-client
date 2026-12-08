from enum import StrEnum


class AddressDecodeDtoType(StrEnum):
    BASE = "base"
    BYRON = "byron"
    ENTERPRISE = "enterprise"
    POINTER = "pointer"
    REWARD = "reward"

    def __str__(self) -> str:
        return str(self.value)
