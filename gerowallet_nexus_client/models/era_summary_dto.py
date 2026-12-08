from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EraSummaryDto")


@_attrs_define
class EraSummaryDto:
    """A single era in the chain's hard-fork history

    Attributes:
        era (int | Unset): Era number. 1 is Byron, 2 Shelley, and so on. Example: 2.
        name (str | Unset): Era name Example: Shelley.
        start_slot (int | Unset): Absolute slot the era began at Example: 4492800.
        start_epoch (int | Unset): Epoch the era began at Example: 208.
        slot_length_ms (int | Unset): Slot duration inside this era, in milliseconds Example: 1000.
        epoch_length (int | Unset): Slots per epoch inside this era Example: 432000.
        start_block (int | Unset): Height of the first block of the era. Null for the synthesized Byron era. Example:
            4490511.
        start_block_hash (str | Unset): Hash of the first block of the era. Null for the synthesized Byron era. Example:
            aa83acbf5904c0edfe4d79b3689d3d00fcfc553cf360fd2229b98d464c28e9de.
    """

    era: int | Unset = UNSET
    name: str | Unset = UNSET
    start_slot: int | Unset = UNSET
    start_epoch: int | Unset = UNSET
    slot_length_ms: int | Unset = UNSET
    epoch_length: int | Unset = UNSET
    start_block: int | Unset = UNSET
    start_block_hash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        era = self.era

        name = self.name

        start_slot = self.start_slot

        start_epoch = self.start_epoch

        slot_length_ms = self.slot_length_ms

        epoch_length = self.epoch_length

        start_block = self.start_block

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
        era = d.pop("era", UNSET)

        name = d.pop("name", UNSET)

        start_slot = d.pop("startSlot", UNSET)

        start_epoch = d.pop("startEpoch", UNSET)

        slot_length_ms = d.pop("slotLengthMs", UNSET)

        epoch_length = d.pop("epochLength", UNSET)

        start_block = d.pop("startBlock", UNSET)

        start_block_hash = d.pop("startBlockHash", UNSET)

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
