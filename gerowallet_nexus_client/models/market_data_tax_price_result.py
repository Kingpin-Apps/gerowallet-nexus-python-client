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
        unit (None | str | Unset):
        time (int | None | Unset):
        price_ada (None | str | Unset):
        price_time (int | None | Unset):
        ada_usd (None | str | Unset):
        ada_usd_sample_time (int | None | Unset):
        missing (list[str] | None | Unset):
    """

    unit: None | str | Unset = UNSET
    time: int | None | Unset = UNSET
    price_ada: None | str | Unset = UNSET
    price_time: int | None | Unset = UNSET
    ada_usd: None | str | Unset = UNSET
    ada_usd_sample_time: int | None | Unset = UNSET
    missing: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        time: int | None | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        else:
            time = self.time

        price_ada: None | str | Unset
        if isinstance(self.price_ada, Unset):
            price_ada = UNSET
        else:
            price_ada = self.price_ada

        price_time: int | None | Unset
        if isinstance(self.price_time, Unset):
            price_time = UNSET
        else:
            price_time = self.price_time

        ada_usd: None | str | Unset
        if isinstance(self.ada_usd, Unset):
            ada_usd = UNSET
        else:
            ada_usd = self.ada_usd

        ada_usd_sample_time: int | None | Unset
        if isinstance(self.ada_usd_sample_time, Unset):
            ada_usd_sample_time = UNSET
        else:
            ada_usd_sample_time = self.ada_usd_sample_time

        missing: list[str] | None | Unset
        if isinstance(self.missing, Unset):
            missing = UNSET
        elif isinstance(self.missing, list):
            missing = self.missing

        else:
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

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        def _parse_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time = _parse_time(d.pop("time", UNSET))

        def _parse_price_ada(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_ada = _parse_price_ada(d.pop("priceAda", UNSET))

        def _parse_price_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_time = _parse_price_time(d.pop("priceTime", UNSET))

        def _parse_ada_usd(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ada_usd = _parse_ada_usd(d.pop("adaUsd", UNSET))

        def _parse_ada_usd_sample_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ada_usd_sample_time = _parse_ada_usd_sample_time(d.pop("adaUsdSampleTime", UNSET))

        def _parse_missing(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                missing_type_0 = cast(list[str], data)

                return missing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        missing = _parse_missing(d.pop("missing", UNSET))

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
