from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EpochDto")


@_attrs_define
class EpochDto:
    """Epoch information including statistics and metrics

    Attributes:
        epoch (int): Epoch number Example: 500.
        start_time (int | None | Unset): Epoch start time (Unix timestamp) Example: 1697500800.
        end_time (int | None | Unset): Epoch end time (Unix timestamp) Example: 1697932800.
        first_block_time (int | None | Unset): First block time in epoch (Unix timestamp) Example: 1697500805.
        last_block_time (int | None | Unset): Last block time in epoch (Unix timestamp) Example: 1697932795.
        block_count (int | None | Unset): Number of blocks in epoch Example: 21600.
        tx_count (int | None | Unset): Number of transactions in epoch Example: 150000.
        output (None | str | Unset): Total output amount in lovelaces Example: 25000000000000.
        fees (None | str | Unset): Total fees in lovelaces Example: 180000000.
        active_stake (None | str | Unset): Active stake in lovelaces Example: 24000000000000000.
    """

    epoch: int
    start_time: int | None | Unset = UNSET
    end_time: int | None | Unset = UNSET
    first_block_time: int | None | Unset = UNSET
    last_block_time: int | None | Unset = UNSET
    block_count: int | None | Unset = UNSET
    tx_count: int | None | Unset = UNSET
    output: None | str | Unset = UNSET
    fees: None | str | Unset = UNSET
    active_stake: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        start_time: int | None | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        end_time: int | None | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        first_block_time: int | None | Unset
        if isinstance(self.first_block_time, Unset):
            first_block_time = UNSET
        else:
            first_block_time = self.first_block_time

        last_block_time: int | None | Unset
        if isinstance(self.last_block_time, Unset):
            last_block_time = UNSET
        else:
            last_block_time = self.last_block_time

        block_count: int | None | Unset
        if isinstance(self.block_count, Unset):
            block_count = UNSET
        else:
            block_count = self.block_count

        tx_count: int | None | Unset
        if isinstance(self.tx_count, Unset):
            tx_count = UNSET
        else:
            tx_count = self.tx_count

        output: None | str | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        else:
            output = self.output

        fees: None | str | Unset
        if isinstance(self.fees, Unset):
            fees = UNSET
        else:
            fees = self.fees

        active_stake: None | str | Unset
        if isinstance(self.active_stake, Unset):
            active_stake = UNSET
        else:
            active_stake = self.active_stake

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "epoch": epoch,
            }
        )
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if first_block_time is not UNSET:
            field_dict["firstBlockTime"] = first_block_time
        if last_block_time is not UNSET:
            field_dict["lastBlockTime"] = last_block_time
        if block_count is not UNSET:
            field_dict["blockCount"] = block_count
        if tx_count is not UNSET:
            field_dict["txCount"] = tx_count
        if output is not UNSET:
            field_dict["output"] = output
        if fees is not UNSET:
            field_dict["fees"] = fees
        if active_stake is not UNSET:
            field_dict["activeStake"] = active_stake

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch = d.pop("epoch")

        def _parse_start_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        start_time = _parse_start_time(d.pop("startTime", UNSET))

        def _parse_end_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        end_time = _parse_end_time(d.pop("endTime", UNSET))

        def _parse_first_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        first_block_time = _parse_first_block_time(d.pop("firstBlockTime", UNSET))

        def _parse_last_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_block_time = _parse_last_block_time(d.pop("lastBlockTime", UNSET))

        def _parse_block_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_count = _parse_block_count(d.pop("blockCount", UNSET))

        def _parse_tx_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_count = _parse_tx_count(d.pop("txCount", UNSET))

        def _parse_output(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

        def _parse_fees(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fees = _parse_fees(d.pop("fees", UNSET))

        def _parse_active_stake(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        active_stake = _parse_active_stake(d.pop("activeStake", UNSET))

        epoch_dto = cls(
            epoch=epoch,
            start_time=start_time,
            end_time=end_time,
            first_block_time=first_block_time,
            last_block_time=last_block_time,
            block_count=block_count,
            tx_count=tx_count,
            output=output,
            fees=fees,
            active_stake=active_stake,
        )

        epoch_dto.additional_properties = d
        return epoch_dto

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
