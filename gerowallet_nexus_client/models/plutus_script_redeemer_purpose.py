from enum import StrEnum


class PlutusScriptRedeemerPurpose(StrEnum):
    CERT = "cert"
    MINT = "mint"
    REWARD = "reward"
    SPEND = "spend"

    def __str__(self) -> str:
        return str(self.value)
