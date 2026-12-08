from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IpfsPinEntry")


@_attrs_define
class IpfsPinEntry:
    """
    Attributes:
        cid (str | Unset):
        size_bytes (int | Unset):
        pinned_at (datetime.datetime | Unset):
    """

    cid: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    pinned_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cid = self.cid

        size_bytes = self.size_bytes

        pinned_at: str | Unset = UNSET
        if not isinstance(self.pinned_at, Unset):
            pinned_at = self.pinned_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cid is not UNSET:
            field_dict["cid"] = cid
        if size_bytes is not UNSET:
            field_dict["sizeBytes"] = size_bytes
        if pinned_at is not UNSET:
            field_dict["pinnedAt"] = pinned_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cid = d.pop("cid", UNSET)

        size_bytes = d.pop("sizeBytes", UNSET)

        _pinned_at = d.pop("pinnedAt", UNSET)
        pinned_at: datetime.datetime | Unset
        if isinstance(_pinned_at, Unset):
            pinned_at = UNSET
        else:
            pinned_at = datetime.datetime.fromisoformat(_pinned_at)

        ipfs_pin_entry = cls(
            cid=cid,
            size_bytes=size_bytes,
            pinned_at=pinned_at,
        )

        ipfs_pin_entry.additional_properties = d
        return ipfs_pin_entry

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
