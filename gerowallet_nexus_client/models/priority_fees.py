from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PriorityFees")


@_attrs_define
class PriorityFees:
    """Per-slot minimum prioritization fee that landed, micro-lamports per compute unit

    Attributes:
        min_ (int | Unset):
        median (int | Unset):
        p75 (int | Unset):
        p90 (int | Unset):
        max_ (int | Unset):
    """

    min_: int | Unset = UNSET
    median: int | Unset = UNSET
    p75: int | Unset = UNSET
    p90: int | Unset = UNSET
    max_: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        min_ = self.min_

        median = self.median

        p75 = self.p75

        p90 = self.p90

        max_ = self.max_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if min_ is not UNSET:
            field_dict["min"] = min_
        if median is not UNSET:
            field_dict["median"] = median
        if p75 is not UNSET:
            field_dict["p75"] = p75
        if p90 is not UNSET:
            field_dict["p90"] = p90
        if max_ is not UNSET:
            field_dict["max"] = max_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_ = d.pop("min", UNSET)

        median = d.pop("median", UNSET)

        p75 = d.pop("p75", UNSET)

        p90 = d.pop("p90", UNSET)

        max_ = d.pop("max", UNSET)

        priority_fees = cls(
            min_=min_,
            median=median,
            p75=p75,
            p90=p90,
            max_=max_,
        )

        priority_fees.additional_properties = d
        return priority_fees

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
