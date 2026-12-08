from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BitcoinAddressTxDto")


@_attrs_define
class BitcoinAddressTxDto:
    """Confirmed transaction summary for an address (funding or spending)

    Attributes:
        txid (None | str | Unset):
        block_height (int | None | Unset): Confirmation block height
        block_hash (None | str | Unset): Confirmation block hash
        block_time (int | None | Unset): Confirmation block time (epoch seconds)
    """

    txid: None | str | Unset = UNSET
    block_height: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    block_time: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid: None | str | Unset
        if isinstance(self.txid, Unset):
            txid = UNSET
        else:
            txid = self.txid

        block_height: int | None | Unset
        if isinstance(self.block_height, Unset):
            block_height = UNSET
        else:
            block_height = self.block_height

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if txid is not UNSET:
            field_dict["txid"] = txid
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_txid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        txid = _parse_txid(d.pop("txid", UNSET))

        def _parse_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_height = _parse_block_height(d.pop("blockHeight", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("blockHash", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        bitcoin_address_tx_dto = cls(
            txid=txid,
            block_height=block_height,
            block_hash=block_hash,
            block_time=block_time,
        )

        bitcoin_address_tx_dto.additional_properties = d
        return bitcoin_address_tx_dto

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
