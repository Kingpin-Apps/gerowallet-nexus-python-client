from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Tip")


@_attrs_define
class Tip:
    """
    Attributes:
        block_number (int | None | Unset):
        block_hash (None | str | Unset):
        timestamp (int | None | Unset):
        age_ms (int | None | Unset):
        finalized_block_number (int | None | Unset):
        finalized_block_hash (None | str | Unset):
        l_1_finalized_block_number (int | None | Unset):
    """

    block_number: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    timestamp: int | None | Unset = UNSET
    age_ms: int | None | Unset = UNSET
    finalized_block_number: int | None | Unset = UNSET
    finalized_block_hash: None | str | Unset = UNSET
    l_1_finalized_block_number: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        block_number: int | None | Unset
        if isinstance(self.block_number, Unset):
            block_number = UNSET
        else:
            block_number = self.block_number

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        timestamp: int | None | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = self.timestamp

        age_ms: int | None | Unset
        if isinstance(self.age_ms, Unset):
            age_ms = UNSET
        else:
            age_ms = self.age_ms

        finalized_block_number: int | None | Unset
        if isinstance(self.finalized_block_number, Unset):
            finalized_block_number = UNSET
        else:
            finalized_block_number = self.finalized_block_number

        finalized_block_hash: None | str | Unset
        if isinstance(self.finalized_block_hash, Unset):
            finalized_block_hash = UNSET
        else:
            finalized_block_hash = self.finalized_block_hash

        l_1_finalized_block_number: int | None | Unset
        if isinstance(self.l_1_finalized_block_number, Unset):
            l_1_finalized_block_number = UNSET
        else:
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

        def _parse_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_number = _parse_block_number(d.pop("blockNumber", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("blockHash", UNSET))

        def _parse_timestamp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_age_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        age_ms = _parse_age_ms(d.pop("ageMs", UNSET))

        def _parse_finalized_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        finalized_block_number = _parse_finalized_block_number(d.pop("finalizedBlockNumber", UNSET))

        def _parse_finalized_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finalized_block_hash = _parse_finalized_block_hash(d.pop("finalizedBlockHash", UNSET))

        def _parse_l_1_finalized_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        l_1_finalized_block_number = _parse_l_1_finalized_block_number(d.pop("l1FinalizedBlockNumber", UNSET))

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
