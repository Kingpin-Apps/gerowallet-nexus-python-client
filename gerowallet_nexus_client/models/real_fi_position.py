from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiPosition")


@_attrs_define
class RealFiPosition:
    """A wallet's staked RealFi position

    Attributes:
        total_sus_dr (str | Unset): sUSDr held, smallest unit Example: 12106421500.
        total_us_dr_value (str | Unset): Current USDr value of that sUSDr, smallest unit Example: 12482143672.
        principal (str | Unset): USDr originally staked, smallest unit Example: 12100000000.
        earned (str | Unset): Yield accrued, smallest unit Example: 382143672.
        yield_percent (float | Unset): Yield to date as a percent (3.16 means 3.16%). NOT an APY. Example: 3.16.
    """

    total_sus_dr: str | Unset = UNSET
    total_us_dr_value: str | Unset = UNSET
    principal: str | Unset = UNSET
    earned: str | Unset = UNSET
    yield_percent: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_sus_dr = self.total_sus_dr

        total_us_dr_value = self.total_us_dr_value

        principal = self.principal

        earned = self.earned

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
        total_sus_dr = d.pop("totalSUSDr", UNSET)

        total_us_dr_value = d.pop("totalUSDrValue", UNSET)

        principal = d.pop("principal", UNSET)

        earned = d.pop("earned", UNSET)

        yield_percent = d.pop("yieldPercent", UNSET)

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
