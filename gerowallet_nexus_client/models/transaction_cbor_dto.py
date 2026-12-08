from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TransactionCborDto")


@_attrs_define
class TransactionCborDto:
    """
    Attributes:
        tx_hash (None | str | Unset):
        block_hash (None | str | Unset):
        block_height (int | None | Unset):
        epoch_no (int | None | Unset):
        absolute_slot (int | None | Unset):
        tx_timestamp (None | str | Unset):
        cbor (None | str | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    block_height: int | None | Unset = UNSET
    epoch_no: int | None | Unset = UNSET
    absolute_slot: int | None | Unset = UNSET
    tx_timestamp: None | str | Unset = UNSET
    cbor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        block_height: int | None | Unset
        if isinstance(self.block_height, Unset):
            block_height = UNSET
        else:
            block_height = self.block_height

        epoch_no: int | None | Unset
        if isinstance(self.epoch_no, Unset):
            epoch_no = UNSET
        else:
            epoch_no = self.epoch_no

        absolute_slot: int | None | Unset
        if isinstance(self.absolute_slot, Unset):
            absolute_slot = UNSET
        else:
            absolute_slot = self.absolute_slot

        tx_timestamp: None | str | Unset
        if isinstance(self.tx_timestamp, Unset):
            tx_timestamp = UNSET
        else:
            tx_timestamp = self.tx_timestamp

        cbor: None | str | Unset
        if isinstance(self.cbor, Unset):
            cbor = UNSET
        else:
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

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("blockHash", UNSET))

        def _parse_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_height = _parse_block_height(d.pop("blockHeight", UNSET))

        def _parse_epoch_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch_no = _parse_epoch_no(d.pop("epochNo", UNSET))

        def _parse_absolute_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        absolute_slot = _parse_absolute_slot(d.pop("absoluteSlot", UNSET))

        def _parse_tx_timestamp(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_timestamp = _parse_tx_timestamp(d.pop("txTimestamp", UNSET))

        def _parse_cbor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cbor = _parse_cbor(d.pop("cbor", UNSET))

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
