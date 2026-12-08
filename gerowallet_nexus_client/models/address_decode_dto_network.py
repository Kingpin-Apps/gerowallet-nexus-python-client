from enum import StrEnum


class AddressDecodeDtoNetwork(StrEnum):
    MAINNET = "mainnet"
    TESTNET = "testnet"

    def __str__(self) -> str:
        return str(self.value)
