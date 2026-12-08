from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_currency_rate_response_rates_type_0 import MarketDataCurrencyRateResponseRatesType0


T = TypeVar("T", bound="MarketDataCurrencyRateResponse")


@_attrs_define
class MarketDataCurrencyRateResponse:
    """
    Attributes:
        ada_usd (float | None | Unset):
        ada_usd_24h (float | None | Unset):
        ada_usd_7d (float | None | Unset):
        ada_usd_30d (float | None | Unset):
        rates (MarketDataCurrencyRateResponseRatesType0 | None | Unset):
    """

    ada_usd: float | None | Unset = UNSET
    ada_usd_24h: float | None | Unset = UNSET
    ada_usd_7d: float | None | Unset = UNSET
    ada_usd_30d: float | None | Unset = UNSET
    rates: MarketDataCurrencyRateResponseRatesType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_currency_rate_response_rates_type_0 import MarketDataCurrencyRateResponseRatesType0

        ada_usd: float | None | Unset
        if isinstance(self.ada_usd, Unset):
            ada_usd = UNSET
        else:
            ada_usd = self.ada_usd

        ada_usd_24h: float | None | Unset
        if isinstance(self.ada_usd_24h, Unset):
            ada_usd_24h = UNSET
        else:
            ada_usd_24h = self.ada_usd_24h

        ada_usd_7d: float | None | Unset
        if isinstance(self.ada_usd_7d, Unset):
            ada_usd_7d = UNSET
        else:
            ada_usd_7d = self.ada_usd_7d

        ada_usd_30d: float | None | Unset
        if isinstance(self.ada_usd_30d, Unset):
            ada_usd_30d = UNSET
        else:
            ada_usd_30d = self.ada_usd_30d

        rates: dict[str, Any] | None | Unset
        if isinstance(self.rates, Unset):
            rates = UNSET
        elif isinstance(self.rates, MarketDataCurrencyRateResponseRatesType0):
            rates = self.rates.to_dict()
        else:
            rates = self.rates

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
        from ..models.market_data_currency_rate_response_rates_type_0 import MarketDataCurrencyRateResponseRatesType0

        d = dict(src_dict)

        def _parse_ada_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ada_usd = _parse_ada_usd(d.pop("adaUsd", UNSET))

        def _parse_ada_usd_24h(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ada_usd_24h = _parse_ada_usd_24h(d.pop("adaUsd24H", UNSET))

        def _parse_ada_usd_7d(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ada_usd_7d = _parse_ada_usd_7d(d.pop("adaUsd7D", UNSET))

        def _parse_ada_usd_30d(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ada_usd_30d = _parse_ada_usd_30d(d.pop("adaUsd30D", UNSET))

        def _parse_rates(data: object) -> MarketDataCurrencyRateResponseRatesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rates_type_0 = MarketDataCurrencyRateResponseRatesType0.from_dict(data)

                return rates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataCurrencyRateResponseRatesType0 | None | Unset, data)

        rates = _parse_rates(d.pop("rates", UNSET))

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
