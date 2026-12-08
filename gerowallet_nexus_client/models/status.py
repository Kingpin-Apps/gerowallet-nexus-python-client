from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Status")


@_attrs_define
class Status:
    """UTxO confirmation status

    Attributes:
        confirmed (bool | Unset):
        block_height (int | Unset):
        block_hash (str | Unset):
        block_time (int | Unset):
    """

    confirmed: bool | Unset = UNSET
    block_height: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    block_time: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        confirmed = self.confirmed

        block_height = self.block_height

        block_hash = self.block_hash

        block_time = self.block_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if confirmed is not UNSET:
            field_dict["confirmed"] = confirmed
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirmed = d.pop("confirmed", UNSET)

        block_height = d.pop("blockHeight", UNSET)

        block_hash = d.pop("blockHash", UNSET)

        block_time = d.pop("blockTime", UNSET)

        status = cls(
            confirmed=confirmed,
            block_height=block_height,
            block_hash=block_hash,
            block_time=block_time,
        )

        status.additional_properties = d
        return status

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
