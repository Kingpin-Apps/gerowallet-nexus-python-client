from enum import StrEnum


class SolanaAssetTransferDtoKind(StrEnum):
    COMPRESSED = "compressed"
    CORE = "core"

    def __str__(self) -> str:
        return str(self.value)
