from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTaxPriceResult")


@_attrs_define
class MarketDataTaxPriceResult:
    """
    Attributes:
        unit (str | Unset):
        time (int | Unset):
        price_ada (str | Unset):
        price_time (int | Unset):
        ada_usd (str | Unset):
        ada_usd_sample_time (int | Unset):
        missing (list[str] | Unset):
    """

    unit: str | Unset = UNSET
    time: int | Unset = UNSET
    price_ada: str | Unset = UNSET
    price_time: int | Unset = UNSET
    ada_usd: str | Unset = UNSET
    ada_usd_sample_time: int | Unset = UNSET
    missing: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit = self.unit

        time = self.time

        price_ada = self.price_ada

        price_time = self.price_time

        ada_usd = self.ada_usd

        ada_usd_sample_time = self.ada_usd_sample_time

        missing: list[str] | Unset = UNSET
        if not isinstance(self.missing, Unset):
            missing = self.missing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unit is not UNSET:
            field_dict["unit"] = unit
        if time is not UNSET:
            field_dict["time"] = time
        if price_ada is not UNSET:
            field_dict["priceAda"] = price_ada
        if price_time is not UNSET:
            field_dict["priceTime"] = price_time
        if ada_usd is not UNSET:
            field_dict["adaUsd"] = ada_usd
        if ada_usd_sample_time is not UNSET:
            field_dict["adaUsdSampleTime"] = ada_usd_sample_time
        if missing is not UNSET:
            field_dict["missing"] = missing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unit = d.pop("unit", UNSET)

        time = d.pop("time", UNSET)

        price_ada = d.pop("priceAda", UNSET)

        price_time = d.pop("priceTime", UNSET)

        ada_usd = d.pop("adaUsd", UNSET)

        ada_usd_sample_time = d.pop("adaUsdSampleTime", UNSET)

        missing = cast(list[str], d.pop("missing", UNSET))

        market_data_tax_price_result = cls(
            unit=unit,
            time=time,
            price_ada=price_ada,
            price_time=price_time,
            ada_usd=ada_usd,
            ada_usd_sample_time=ada_usd_sample_time,
            missing=missing,
        )

        market_data_tax_price_result.additional_properties = d
        return market_data_tax_price_result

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
