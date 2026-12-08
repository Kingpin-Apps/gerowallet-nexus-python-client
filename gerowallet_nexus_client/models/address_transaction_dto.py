from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddressTransactionDto")


@_attrs_define
class AddressTransactionDto:
    """
    Attributes:
        tx_hash (str | Unset):
        tx_index (int | Unset):
        block_height (int | Unset):
        block_time (int | Unset):
        epoch_no (int | Unset):
        slot (int | Unset):
        input_ (bool | Unset):
        output (bool | Unset):
    """

    tx_hash: str | Unset = UNSET
    tx_index: int | Unset = UNSET
    block_height: int | Unset = UNSET
    block_time: int | Unset = UNSET
    epoch_no: int | Unset = UNSET
    slot: int | Unset = UNSET
    input_: bool | Unset = UNSET
    output: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        tx_index = self.tx_index

        block_height = self.block_height

        block_time = self.block_time

        epoch_no = self.epoch_no

        slot = self.slot

        input_ = self.input_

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
        tx_hash = d.pop("txHash", UNSET)

        tx_index = d.pop("txIndex", UNSET)

        block_height = d.pop("blockHeight", UNSET)

        block_time = d.pop("blockTime", UNSET)

        epoch_no = d.pop("epochNo", UNSET)

        slot = d.pop("slot", UNSET)

        input_ = d.pop("input", UNSET)

        output = d.pop("output", UNSET)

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
