from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MidnightStatusTip")


@_attrs_define
class MidnightStatusTip:
    """The last tip read from the indexer Nexus reads

    Attributes:
        height (int | Unset): Block height Example: 1234567.
        time (str | Unset): Block time, ISO-8601 UTC Example: 2026-01-01T00:00:00Z.
        age_seconds (int | Unset): Seconds between the block time and now on the server, so a client's clock doesn't
            matter; keeps growing while the indexer is stopped or unreachable Example: 4.
    """

    height: int | Unset = UNSET
    time: str | Unset = UNSET
    age_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        height = self.height

        time = self.time

        age_seconds = self.age_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if height is not UNSET:
            field_dict["height"] = height
        if time is not UNSET:
            field_dict["time"] = time
        if age_seconds is not UNSET:
            field_dict["ageSeconds"] = age_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        height = d.pop("height", UNSET)

        time = d.pop("time", UNSET)

        age_seconds = d.pop("ageSeconds", UNSET)

        midnight_status_tip = cls(
            height=height,
            time=time,
            age_seconds=age_seconds,
        )

        midnight_status_tip.additional_properties = d
        return midnight_status_tip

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
