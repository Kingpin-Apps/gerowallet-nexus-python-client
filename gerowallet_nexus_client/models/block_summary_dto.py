from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BlockSummaryDto")


@_attrs_define
class BlockSummaryDto:
    """
    Attributes:
        hash_ (str | Unset):
        time (int | Unset):
        number (int | Unset):
        slot (int | Unset):
        epoch (int | Unset):
        era (int | Unset):
        output (int | Unset):
        fees (int | Unset):
        slot_leader (str | Unset):
        size (int | Unset):
        tx_count (int | Unset):
        issuer_key (str | Unset):
    """

    hash_: str | Unset = UNSET
    time: int | Unset = UNSET
    number: int | Unset = UNSET
    slot: int | Unset = UNSET
    epoch: int | Unset = UNSET
    era: int | Unset = UNSET
    output: int | Unset = UNSET
    fees: int | Unset = UNSET
    slot_leader: str | Unset = UNSET
    size: int | Unset = UNSET
    tx_count: int | Unset = UNSET
    issuer_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        time = self.time

        number = self.number

        slot = self.slot

        epoch = self.epoch

        era = self.era

        output = self.output

        fees = self.fees

        slot_leader = self.slot_leader

        size = self.size

        tx_count = self.tx_count

        issuer_key = self.issuer_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if time is not UNSET:
            field_dict["time"] = time
        if number is not UNSET:
            field_dict["number"] = number
        if slot is not UNSET:
            field_dict["slot"] = slot
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if era is not UNSET:
            field_dict["era"] = era
        if output is not UNSET:
            field_dict["output"] = output
        if fees is not UNSET:
            field_dict["fees"] = fees
        if slot_leader is not UNSET:
            field_dict["slotLeader"] = slot_leader
        if size is not UNSET:
            field_dict["size"] = size
        if tx_count is not UNSET:
            field_dict["txCount"] = tx_count
        if issuer_key is not UNSET:
            field_dict["issuerKey"] = issuer_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        time = d.pop("time", UNSET)

        number = d.pop("number", UNSET)

        slot = d.pop("slot", UNSET)

        epoch = d.pop("epoch", UNSET)

        era = d.pop("era", UNSET)

        output = d.pop("output", UNSET)

        fees = d.pop("fees", UNSET)

        slot_leader = d.pop("slotLeader", UNSET)

        size = d.pop("size", UNSET)

        tx_count = d.pop("txCount", UNSET)

        issuer_key = d.pop("issuerKey", UNSET)

        block_summary_dto = cls(
            hash_=hash_,
            time=time,
            number=number,
            slot=slot,
            epoch=epoch,
            era=era,
            output=output,
            fees=fees,
            slot_leader=slot_leader,
            size=size,
            tx_count=tx_count,
            issuer_key=issuer_key,
        )

        block_summary_dto.additional_properties = d
        return block_summary_dto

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
