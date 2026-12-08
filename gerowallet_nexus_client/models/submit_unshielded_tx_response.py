from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitUnshieldedTxResponse")


@_attrs_define
class SubmitUnshieldedTxResponse:
    """
    Attributes:
        tx_hash (None | str | Unset):
        status (None | str | Unset):
        block_hash (None | str | Unset):
        block_height (int | None | Unset):
        ledger_tx_hash (None | str | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    block_height: int | None | Unset = UNSET
    ledger_tx_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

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

        ledger_tx_hash: None | str | Unset
        if isinstance(self.ledger_tx_hash, Unset):
            ledger_tx_hash = UNSET
        else:
            ledger_tx_hash = self.ledger_tx_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if status is not UNSET:
            field_dict["status"] = status
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if ledger_tx_hash is not UNSET:
            field_dict["ledgerTxHash"] = ledger_tx_hash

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

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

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

        def _parse_ledger_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ledger_tx_hash = _parse_ledger_tx_hash(d.pop("ledgerTxHash", UNSET))

        submit_unshielded_tx_response = cls(
            tx_hash=tx_hash,
            status=status,
            block_hash=block_hash,
            block_height=block_height,
            ledger_tx_hash=ledger_tx_hash,
        )

        submit_unshielded_tx_response.additional_properties = d
        return submit_unshielded_tx_response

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
