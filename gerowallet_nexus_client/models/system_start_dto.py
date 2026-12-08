from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SystemStartDto")


@_attrs_define
class SystemStartDto:
    """Genesis system start time of the network

    Attributes:
        unix_time (int | Unset): System start as a Unix timestamp in seconds Example: 1506203091.
        iso_time (str | Unset): System start as an ISO-8601 UTC instant Example: 2017-09-23T21:44:51Z.
    """

    unix_time: int | Unset = UNSET
    iso_time: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unix_time = self.unix_time

        iso_time = self.iso_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unix_time is not UNSET:
            field_dict["unixTime"] = unix_time
        if iso_time is not UNSET:
            field_dict["isoTime"] = iso_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unix_time = d.pop("unixTime", UNSET)

        iso_time = d.pop("isoTime", UNSET)

        system_start_dto = cls(
            unix_time=unix_time,
            iso_time=iso_time,
        )

        system_start_dto.additional_properties = d
        return system_start_dto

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
