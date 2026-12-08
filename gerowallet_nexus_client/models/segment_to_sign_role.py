from enum import StrEnum


class SegmentToSignRole(StrEnum):
    NIGHTEXTERNAL = "NightExternal"
    ZSWAP = "Zswap"

    def __str__(self) -> str:
        return str(self.value)
