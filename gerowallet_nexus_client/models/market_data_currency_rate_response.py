from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_currency_rate_response_rates import MarketDataCurrencyRateResponseRates


T = TypeVar("T", bound="MarketDataCurrencyRateResponse")


@_attrs_define
class MarketDataCurrencyRateResponse:
    """
    Attributes:
        ada_usd (float | Unset):
        ada_usd_24h (float | Unset):
        ada_usd_7d (float | Unset):
        ada_usd_30d (float | Unset):
        rates (MarketDataCurrencyRateResponseRates | Unset):
    """

    ada_usd: float | Unset = UNSET
    ada_usd_24h: float | Unset = UNSET
    ada_usd_7d: float | Unset = UNSET
    ada_usd_30d: float | Unset = UNSET
    rates: MarketDataCurrencyRateResponseRates | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ada_usd = self.ada_usd

        ada_usd_24h = self.ada_usd_24h

        ada_usd_7d = self.ada_usd_7d

        ada_usd_30d = self.ada_usd_30d

        rates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = self.rates.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ada_usd is not UNSET:
            field_dict["adaUsd"] = ada_usd
        if ada_usd_24h is not UNSET:
            field_dict["adaUsd24H"] = ada_usd_24h
        if ada_usd_7d is not UNSET:
            field_dict["adaUsd7D"] = ada_usd_7d
        if ada_usd_30d is not UNSET:
            field_dict["adaUsd30D"] = ada_usd_30d
        if rates is not UNSET:
            field_dict["rates"] = rates

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_currency_rate_response_rates import MarketDataCurrencyRateResponseRates

        d = dict(src_dict)
        ada_usd = d.pop("adaUsd", UNSET)

        ada_usd_24h = d.pop("adaUsd24H", UNSET)

        ada_usd_7d = d.pop("adaUsd7D", UNSET)

        ada_usd_30d = d.pop("adaUsd30D", UNSET)

        _rates = d.pop("rates", UNSET)
        rates: MarketDataCurrencyRateResponseRates | Unset
        if isinstance(_rates, Unset):
            rates = UNSET
        else:
            rates = MarketDataCurrencyRateResponseRates.from_dict(_rates)

        market_data_currency_rate_response = cls(
            ada_usd=ada_usd,
            ada_usd_24h=ada_usd_24h,
            ada_usd_7d=ada_usd_7d,
            ada_usd_30d=ada_usd_30d,
            rates=rates,
        )

        market_data_currency_rate_response.additional_properties = d
        return market_data_currency_rate_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
