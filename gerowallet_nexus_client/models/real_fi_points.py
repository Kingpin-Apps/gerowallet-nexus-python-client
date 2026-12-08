from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiPoints")


@_attrs_define
class RealFiPoints:
    """RealFi points balance; null fields mean no record yet

    Attributes:
        points_balance (float | Unset): Current points balance Example: 24850.
        potential_points (float | Unset): Points pending / not yet credited Example: 3120.
        multiplier (float | Unset): Daily multiplier applied to earning (RealFi's day_multiplier) Example: 1.5.
    """

    points_balance: float | Unset = UNSET
    potential_points: float | Unset = UNSET
    multiplier: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        points_balance = self.points_balance

        potential_points = self.potential_points

        multiplier = self.multiplier

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if points_balance is not UNSET:
            field_dict["pointsBalance"] = points_balance
        if potential_points is not UNSET:
            field_dict["potentialPoints"] = potential_points
        if multiplier is not UNSET:
            field_dict["multiplier"] = multiplier

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        points_balance = d.pop("pointsBalance", UNSET)

        potential_points = d.pop("potentialPoints", UNSET)

        multiplier = d.pop("multiplier", UNSET)

        real_fi_points = cls(
            points_balance=points_balance,
            potential_points=potential_points,
            multiplier=multiplier,
        )

        real_fi_points.additional_properties = d
        return real_fi_points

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
