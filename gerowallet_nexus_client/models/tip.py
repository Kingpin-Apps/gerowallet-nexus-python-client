from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Tip")


@_attrs_define
class Tip:
    """
    Attributes:
        block_number (int | Unset):
        block_hash (str | Unset):
        timestamp (int | Unset):
        age_ms (int | Unset):
        finalized_block_number (int | Unset):
        finalized_block_hash (str | Unset):
        l_1_finalized_block_number (int | Unset):
    """

    block_number: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    timestamp: int | Unset = UNSET
    age_ms: int | Unset = UNSET
    finalized_block_number: int | Unset = UNSET
    finalized_block_hash: str | Unset = UNSET
    l_1_finalized_block_number: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        block_number = self.block_number

        block_hash = self.block_hash

        timestamp = self.timestamp

        age_ms = self.age_ms

        finalized_block_number = self.finalized_block_number

        finalized_block_hash = self.finalized_block_hash

        l_1_finalized_block_number = self.l_1_finalized_block_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if age_ms is not UNSET:
            field_dict["ageMs"] = age_ms
        if finalized_block_number is not UNSET:
            field_dict["finalizedBlockNumber"] = finalized_block_number
        if finalized_block_hash is not UNSET:
            field_dict["finalizedBlockHash"] = finalized_block_hash
        if l_1_finalized_block_number is not UNSET:
            field_dict["l1FinalizedBlockNumber"] = l_1_finalized_block_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        block_number = d.pop("blockNumber", UNSET)

        block_hash = d.pop("blockHash", UNSET)

        timestamp = d.pop("timestamp", UNSET)

        age_ms = d.pop("ageMs", UNSET)

        finalized_block_number = d.pop("finalizedBlockNumber", UNSET)

        finalized_block_hash = d.pop("finalizedBlockHash", UNSET)

        l_1_finalized_block_number = d.pop("l1FinalizedBlockNumber", UNSET)

        tip = cls(
            block_number=block_number,
            block_hash=block_hash,
            timestamp=timestamp,
            age_ms=age_ms,
            finalized_block_number=finalized_block_number,
            finalized_block_hash=finalized_block_hash,
            l_1_finalized_block_number=l_1_finalized_block_number,
        )

        tip.additional_properties = d
        return tip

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
