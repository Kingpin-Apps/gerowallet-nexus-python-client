from enum import StrEnum


class ReferenceScriptDtoType(StrEnum):
    NATIVE = "native"
    PLUTUSV1 = "plutusV1"
    PLUTUSV2 = "plutusV2"
    PLUTUSV3 = "plutusV3"

    def __str__(self) -> str:
        return str(self.value)
