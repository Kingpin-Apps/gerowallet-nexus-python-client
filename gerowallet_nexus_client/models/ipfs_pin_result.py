from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IpfsPinResult")


@_attrs_define
class IpfsPinResult:
    """
    Attributes:
        cid (str | Unset):
        pinned (bool | Unset):
        size_bytes (int | Unset):
    """

    cid: str | Unset = UNSET
    pinned: bool | Unset = UNSET
    size_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cid = self.cid

        pinned = self.pinned

        size_bytes = self.size_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cid is not UNSET:
            field_dict["cid"] = cid
        if pinned is not UNSET:
            field_dict["pinned"] = pinned
        if size_bytes is not UNSET:
            field_dict["sizeBytes"] = size_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cid = d.pop("cid", UNSET)

        pinned = d.pop("pinned", UNSET)

        size_bytes = d.pop("sizeBytes", UNSET)

        ipfs_pin_result = cls(
            cid=cid,
            pinned=pinned,
            size_bytes=size_bytes,
        )

        ipfs_pin_result.additional_properties = d
        return ipfs_pin_result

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
