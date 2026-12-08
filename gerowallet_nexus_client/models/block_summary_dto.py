from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BlockSummaryDto")


@_attrs_define
class BlockSummaryDto:
    """
    Attributes:
        hash_ (None | str | Unset):
        time (int | None | Unset):
        number (int | None | Unset):
        slot (int | None | Unset):
        epoch (int | None | Unset):
        era (int | None | Unset):
        output (int | None | Unset):
        fees (int | None | Unset):
        slot_leader (None | str | Unset):
        size (int | None | Unset):
        tx_count (int | None | Unset):
        issuer_key (None | str | Unset):
    """

    hash_: None | str | Unset = UNSET
    time: int | None | Unset = UNSET
    number: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    epoch: int | None | Unset = UNSET
    era: int | None | Unset = UNSET
    output: int | None | Unset = UNSET
    fees: int | None | Unset = UNSET
    slot_leader: None | str | Unset = UNSET
    size: int | None | Unset = UNSET
    tx_count: int | None | Unset = UNSET
    issuer_key: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        time: int | None | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        else:
            time = self.time

        number: int | None | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        era: int | None | Unset
        if isinstance(self.era, Unset):
            era = UNSET
        else:
            era = self.era

        output: int | None | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        else:
            output = self.output

        fees: int | None | Unset
        if isinstance(self.fees, Unset):
            fees = UNSET
        else:
            fees = self.fees

        slot_leader: None | str | Unset
        if isinstance(self.slot_leader, Unset):
            slot_leader = UNSET
        else:
            slot_leader = self.slot_leader

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        tx_count: int | None | Unset
        if isinstance(self.tx_count, Unset):
            tx_count = UNSET
        else:
            tx_count = self.tx_count

        issuer_key: None | str | Unset
        if isinstance(self.issuer_key, Unset):
            issuer_key = UNSET
        else:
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

        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))

        def _parse_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time = _parse_time(d.pop("time", UNSET))

        def _parse_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_era(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        era = _parse_era(d.pop("era", UNSET))

        def _parse_output(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

        def _parse_fees(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fees = _parse_fees(d.pop("fees", UNSET))

        def _parse_slot_leader(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slot_leader = _parse_slot_leader(d.pop("slotLeader", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        def _parse_tx_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_count = _parse_tx_count(d.pop("txCount", UNSET))

        def _parse_issuer_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer_key = _parse_issuer_key(d.pop("issuerKey", UNSET))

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
