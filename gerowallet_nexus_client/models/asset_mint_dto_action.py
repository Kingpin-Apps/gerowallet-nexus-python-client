from enum import StrEnum


class AssetMintDtoAction(StrEnum):
    BURN = "BURN"
    MINT = "MINT"

    def __str__(self) -> str:
        return str(self.value)
