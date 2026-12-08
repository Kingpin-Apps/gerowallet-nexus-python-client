from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IpfsStat")


@_attrs_define
class IpfsStat:
    """
    Attributes:
        cid (None | str | Unset):
        size (int | None | Unset):
        cumulative_size (int | None | Unset):
        type_ (None | str | Unset):
        blocks (int | None | Unset):
    """

    cid: None | str | Unset = UNSET
    size: int | None | Unset = UNSET
    cumulative_size: int | None | Unset = UNSET
    type_: None | str | Unset = UNSET
    blocks: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cid: None | str | Unset
        if isinstance(self.cid, Unset):
            cid = UNSET
        else:
            cid = self.cid

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        cumulative_size: int | None | Unset
        if isinstance(self.cumulative_size, Unset):
            cumulative_size = UNSET
        else:
            cumulative_size = self.cumulative_size

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        blocks: int | None | Unset
        if isinstance(self.blocks, Unset):
            blocks = UNSET
        else:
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

        def _parse_cid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cid = _parse_cid(d.pop("cid", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        def _parse_cumulative_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cumulative_size = _parse_cumulative_size(d.pop("cumulativeSize", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_blocks(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        blocks = _parse_blocks(d.pop("blocks", UNSET))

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
