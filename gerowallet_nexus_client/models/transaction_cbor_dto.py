from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TransactionCborDto")


@_attrs_define
class TransactionCborDto:
    """
    Attributes:
        tx_hash (str | Unset):
        block_hash (str | Unset):
        block_height (int | Unset):
        epoch_no (int | Unset):
        absolute_slot (int | Unset):
        tx_timestamp (str | Unset):
        cbor (str | Unset):
    """

    tx_hash: str | Unset = UNSET
    block_hash: str | Unset = UNSET
    block_height: int | Unset = UNSET
    epoch_no: int | Unset = UNSET
    absolute_slot: int | Unset = UNSET
    tx_timestamp: str | Unset = UNSET
    cbor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        block_hash = self.block_hash

        block_height = self.block_height

        epoch_no = self.epoch_no

        absolute_slot = self.absolute_slot

        tx_timestamp = self.tx_timestamp

        cbor = self.cbor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if epoch_no is not UNSET:
            field_dict["epochNo"] = epoch_no
        if absolute_slot is not UNSET:
            field_dict["absoluteSlot"] = absolute_slot
        if tx_timestamp is not UNSET:
            field_dict["txTimestamp"] = tx_timestamp
        if cbor is not UNSET:
            field_dict["cbor"] = cbor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        block_hash = d.pop("blockHash", UNSET)

        block_height = d.pop("blockHeight", UNSET)

        epoch_no = d.pop("epochNo", UNSET)

        absolute_slot = d.pop("absoluteSlot", UNSET)

        tx_timestamp = d.pop("txTimestamp", UNSET)

        cbor = d.pop("cbor", UNSET)

        transaction_cbor_dto = cls(
            tx_hash=tx_hash,
            block_hash=block_hash,
            block_height=block_height,
            epoch_no=epoch_no,
            absolute_slot=absolute_slot,
            tx_timestamp=tx_timestamp,
            cbor=cbor,
        )

        transaction_cbor_dto.additional_properties = d
        return transaction_cbor_dto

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
