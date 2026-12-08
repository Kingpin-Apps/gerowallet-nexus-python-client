from enum import StrEnum


class MarketDataTokenPriceSource(StrEnum):
    CHAIN = "CHAIN"
    SNEKFUN = "SNEKFUN"
    SNEKFUN_GRADUATE = "SNEKFUN_GRADUATE"
    SOLADA = "SOLADA"
    SOLADA_GRADUATE = "SOLADA_GRADUATE"

    def __str__(self) -> str:
        return str(self.value)
