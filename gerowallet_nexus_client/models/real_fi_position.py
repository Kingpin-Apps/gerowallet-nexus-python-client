from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiPosition")


@_attrs_define
class RealFiPosition:
    """A wallet's staked RealFi position

    Attributes:
        total_sus_dr (None | str | Unset): sUSDr held, smallest unit Example: 12106421500.
        total_us_dr_value (None | str | Unset): Current USDr value of that sUSDr, smallest unit Example: 12482143672.
        principal (None | str | Unset): USDr originally staked, smallest unit Example: 12100000000.
        earned (None | str | Unset): Yield accrued, smallest unit Example: 382143672.
        yield_percent (float | None | Unset): Yield to date as a percent (3.16 means 3.16%). NOT an APY. Example: 3.16.
    """

    total_sus_dr: None | str | Unset = UNSET
    total_us_dr_value: None | str | Unset = UNSET
    principal: None | str | Unset = UNSET
    earned: None | str | Unset = UNSET
    yield_percent: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_sus_dr: None | str | Unset
        if isinstance(self.total_sus_dr, Unset):
            total_sus_dr = UNSET
        else:
            total_sus_dr = self.total_sus_dr

        total_us_dr_value: None | str | Unset
        if isinstance(self.total_us_dr_value, Unset):
            total_us_dr_value = UNSET
        else:
            total_us_dr_value = self.total_us_dr_value

        principal: None | str | Unset
        if isinstance(self.principal, Unset):
            principal = UNSET
        else:
            principal = self.principal

        earned: None | str | Unset
        if isinstance(self.earned, Unset):
            earned = UNSET
        else:
            earned = self.earned

        yield_percent: float | None | Unset
        if isinstance(self.yield_percent, Unset):
            yield_percent = UNSET
        else:
            yield_percent = self.yield_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total_sus_dr is not UNSET:
            field_dict["totalSUSDr"] = total_sus_dr
        if total_us_dr_value is not UNSET:
            field_dict["totalUSDrValue"] = total_us_dr_value
        if principal is not UNSET:
            field_dict["principal"] = principal
        if earned is not UNSET:
            field_dict["earned"] = earned
        if yield_percent is not UNSET:
            field_dict["yieldPercent"] = yield_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_total_sus_dr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_sus_dr = _parse_total_sus_dr(d.pop("totalSUSDr", UNSET))

        def _parse_total_us_dr_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_us_dr_value = _parse_total_us_dr_value(d.pop("totalUSDrValue", UNSET))

        def _parse_principal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        principal = _parse_principal(d.pop("principal", UNSET))

        def _parse_earned(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        earned = _parse_earned(d.pop("earned", UNSET))

        def _parse_yield_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        yield_percent = _parse_yield_percent(d.pop("yieldPercent", UNSET))

        real_fi_position = cls(
            total_sus_dr=total_sus_dr,
            total_us_dr_value=total_us_dr_value,
            principal=principal,
            earned=earned,
            yield_percent=yield_percent,
        )

        real_fi_position.additional_properties = d
        return real_fi_position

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
