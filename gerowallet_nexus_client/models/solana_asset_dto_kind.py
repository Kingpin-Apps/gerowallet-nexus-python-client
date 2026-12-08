from enum import StrEnum


class SolanaAssetDtoKind(StrEnum):
    COMPRESSED = "compressed"
    CORE = "core"

    def __str__(self) -> str:
        return str(self.value)
