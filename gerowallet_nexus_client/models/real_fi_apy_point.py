from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiApyPoint")


@_attrs_define
class RealFiApyPoint:
    """One day of RealFi's published portfolio yield

    Attributes:
        date (None | str | Unset): ISO date, yyyy-MM-dd Example: 2026-09-25.
        apy_percent (float | None | Unset): Portfolio APY that day, percent (8.38 means 8.38%) Example: 8.38.
    """

    date: None | str | Unset = UNSET
    apy_percent: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        else:
            date = self.date

        apy_percent: float | None | Unset
        if isinstance(self.apy_percent, Unset):
            apy_percent = UNSET
        else:
            apy_percent = self.apy_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if date is not UNSET:
            field_dict["date"] = date
        if apy_percent is not UNSET:
            field_dict["apyPercent"] = apy_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date = _parse_date(d.pop("date", UNSET))

        def _parse_apy_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        apy_percent = _parse_apy_percent(d.pop("apyPercent", UNSET))

        real_fi_apy_point = cls(
            date=date,
            apy_percent=apy_percent,
        )

        real_fi_apy_point.additional_properties = d
        return real_fi_apy_point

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
