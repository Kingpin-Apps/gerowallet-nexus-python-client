from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EraSummaryDto")


@_attrs_define
class EraSummaryDto:
    """A single era in the chain's hard-fork history

    Attributes:
        era (int | None | Unset): Era number. 1 is Byron, 2 Shelley, and so on. Example: 2.
        name (None | str | Unset): Era name Example: Shelley.
        start_slot (int | None | Unset): Absolute slot the era began at Example: 4492800.
        start_epoch (int | None | Unset): Epoch the era began at Example: 208.
        slot_length_ms (int | None | Unset): Slot duration inside this era, in milliseconds Example: 1000.
        epoch_length (int | None | Unset): Slots per epoch inside this era Example: 432000.
        start_block (int | None | Unset): Height of the first block of the era. Null for the synthesized Byron era.
            Example: 4490511.
        start_block_hash (None | str | Unset): Hash of the first block of the era. Null for the synthesized Byron era.
            Example: aa83acbf5904c0edfe4d79b3689d3d00fcfc553cf360fd2229b98d464c28e9de.
    """

    era: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    start_slot: int | None | Unset = UNSET
    start_epoch: int | None | Unset = UNSET
    slot_length_ms: int | None | Unset = UNSET
    epoch_length: int | None | Unset = UNSET
    start_block: int | None | Unset = UNSET
    start_block_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        era: int | None | Unset
        if isinstance(self.era, Unset):
            era = UNSET
        else:
            era = self.era

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        start_slot: int | None | Unset
        if isinstance(self.start_slot, Unset):
            start_slot = UNSET
        else:
            start_slot = self.start_slot

        start_epoch: int | None | Unset
        if isinstance(self.start_epoch, Unset):
            start_epoch = UNSET
        else:
            start_epoch = self.start_epoch

        slot_length_ms: int | None | Unset
        if isinstance(self.slot_length_ms, Unset):
            slot_length_ms = UNSET
        else:
            slot_length_ms = self.slot_length_ms

        epoch_length: int | None | Unset
        if isinstance(self.epoch_length, Unset):
            epoch_length = UNSET
        else:
            epoch_length = self.epoch_length

        start_block: int | None | Unset
        if isinstance(self.start_block, Unset):
            start_block = UNSET
        else:
            start_block = self.start_block

        start_block_hash: None | str | Unset
        if isinstance(self.start_block_hash, Unset):
            start_block_hash = UNSET
        else:
            start_block_hash = self.start_block_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if era is not UNSET:
            field_dict["era"] = era
        if name is not UNSET:
            field_dict["name"] = name
        if start_slot is not UNSET:
            field_dict["startSlot"] = start_slot
        if start_epoch is not UNSET:
            field_dict["startEpoch"] = start_epoch
        if slot_length_ms is not UNSET:
            field_dict["slotLengthMs"] = slot_length_ms
        if epoch_length is not UNSET:
            field_dict["epochLength"] = epoch_length
        if start_block is not UNSET:
            field_dict["startBlock"] = start_block
        if start_block_hash is not UNSET:
            field_dict["startBlockHash"] = start_block_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_era(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        era = _parse_era(d.pop("era", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_start_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        start_slot = _parse_start_slot(d.pop("startSlot", UNSET))

        def _parse_start_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        start_epoch = _parse_start_epoch(d.pop("startEpoch", UNSET))

        def _parse_slot_length_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot_length_ms = _parse_slot_length_ms(d.pop("slotLengthMs", UNSET))

        def _parse_epoch_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch_length = _parse_epoch_length(d.pop("epochLength", UNSET))

        def _parse_start_block(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        start_block = _parse_start_block(d.pop("startBlock", UNSET))

        def _parse_start_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_block_hash = _parse_start_block_hash(d.pop("startBlockHash", UNSET))

        era_summary_dto = cls(
            era=era,
            name=name,
            start_slot=start_slot,
            start_epoch=start_epoch,
            slot_length_ms=slot_length_ms,
            epoch_length=epoch_length,
            start_block=start_block,
            start_block_hash=start_block_hash,
        )

        era_summary_dto.additional_properties = d
        return era_summary_dto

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
