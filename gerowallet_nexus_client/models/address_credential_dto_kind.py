from enum import StrEnum


class AddressCredentialDtoKind(StrEnum):
    KEY = "key"
    SCRIPT = "script"

    def __str__(self) -> str:
        return str(self.value)
