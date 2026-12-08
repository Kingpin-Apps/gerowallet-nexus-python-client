from enum import StrEnum


class AccountUpdateDtoAction(StrEnum):
    DEREGISTRATION = "DEREGISTRATION"
    REGISTRATION = "REGISTRATION"

    def __str__(self) -> str:
        return str(self.value)
