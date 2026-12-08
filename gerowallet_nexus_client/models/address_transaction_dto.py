from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddressTransactionDto")


@_attrs_define
class AddressTransactionDto:
    """
    Attributes:
        tx_hash (None | str | Unset):
        tx_index (int | None | Unset):
        block_height (int | None | Unset):
        block_time (int | None | Unset):
        epoch_no (int | None | Unset):
        slot (int | None | Unset):
        input_ (bool | None | Unset):
        output (bool | None | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    tx_index: int | None | Unset = UNSET
    block_height: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    epoch_no: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    input_: bool | None | Unset = UNSET
    output: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        tx_index: int | None | Unset
        if isinstance(self.tx_index, Unset):
            tx_index = UNSET
        else:
            tx_index = self.tx_index

        block_height: int | None | Unset
        if isinstance(self.block_height, Unset):
            block_height = UNSET
        else:
            block_height = self.block_height

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        epoch_no: int | None | Unset
        if isinstance(self.epoch_no, Unset):
            epoch_no = UNSET
        else:
            epoch_no = self.epoch_no

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        input_: bool | None | Unset
        if isinstance(self.input_, Unset):
            input_ = UNSET
        else:
            input_ = self.input_

        output: bool | None | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        else:
            output = self.output

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if tx_index is not UNSET:
            field_dict["txIndex"] = tx_index
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if epoch_no is not UNSET:
            field_dict["epochNo"] = epoch_no
        if slot is not UNSET:
            field_dict["slot"] = slot
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_tx_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_index = _parse_tx_index(d.pop("txIndex", UNSET))

        def _parse_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_height = _parse_block_height(d.pop("blockHeight", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_epoch_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch_no = _parse_epoch_no(d.pop("epochNo", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_input_(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        input_ = _parse_input_(d.pop("input", UNSET))

        def _parse_output(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

        address_transaction_dto = cls(
            tx_hash=tx_hash,
            tx_index=tx_index,
            block_height=block_height,
            block_time=block_time,
            epoch_no=epoch_no,
            slot=slot,
            input_=input_,
            output=output,
        )

        address_transaction_dto.additional_properties = d
        return address_transaction_dto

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
