from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataExclusion")


@_attrs_define
class MarketDataExclusion:
    """One class of trade the list does not cover.

    Attributes:
        code (str | Unset):
        note (str | Unset):
        venues (list[str] | Unset): Venues the exclusion mostly concerns.
    """

    code: str | Unset = UNSET
    note: str | Unset = UNSET
    venues: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        note = self.note

        venues: list[str] | Unset = UNSET
        if not isinstance(self.venues, Unset):
            venues = self.venues

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if note is not UNSET:
            field_dict["note"] = note
        if venues is not UNSET:
            field_dict["venues"] = venues

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        note = d.pop("note", UNSET)

        venues = cast(list[str], d.pop("venues", UNSET))

        market_data_exclusion = cls(
            code=code,
            note=note,
            venues=venues,
        )

        market_data_exclusion.additional_properties = d
        return market_data_exclusion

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
