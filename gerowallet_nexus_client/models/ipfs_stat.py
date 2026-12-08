from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IpfsStat")


@_attrs_define
class IpfsStat:
    """
    Attributes:
        cid (str | Unset):
        size (int | Unset):
        cumulative_size (int | Unset):
        type_ (str | Unset):
        blocks (int | Unset):
    """

    cid: str | Unset = UNSET
    size: int | Unset = UNSET
    cumulative_size: int | Unset = UNSET
    type_: str | Unset = UNSET
    blocks: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cid = self.cid

        size = self.size

        cumulative_size = self.cumulative_size

        type_ = self.type_

        blocks = self.blocks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cid is not UNSET:
            field_dict["cid"] = cid
        if size is not UNSET:
            field_dict["size"] = size
        if cumulative_size is not UNSET:
            field_dict["cumulativeSize"] = cumulative_size
        if type_ is not UNSET:
            field_dict["type"] = type_
        if blocks is not UNSET:
            field_dict["blocks"] = blocks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cid = d.pop("cid", UNSET)

        size = d.pop("size", UNSET)

        cumulative_size = d.pop("cumulativeSize", UNSET)

        type_ = d.pop("type", UNSET)

        blocks = d.pop("blocks", UNSET)

        ipfs_stat = cls(
            cid=cid,
            size=size,
            cumulative_size=cumulative_size,
            type_=type_,
            blocks=blocks,
        )

        ipfs_stat.additional_properties = d
        return ipfs_stat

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
