from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PoolRetirement")


@_attrs_define
class PoolRetirement:
    """
    Attributes:
        block_number (int | None | Unset):
        block_time (int | None | Unset):
        tx_hash (None | str | Unset):
        cert_index (int | None | Unset):
        tx_index (int | None | Unset):
        pool_id (None | str | Unset):
        retirement_epoch (int | None | Unset):
        epoch (int | None | Unset):
        slot (int | None | Unset):
        block_hash (None | str | Unset):
        pool_id_bech_32 (None | str | Unset):
    """

    block_number: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    cert_index: int | None | Unset = UNSET
    tx_index: int | None | Unset = UNSET
    pool_id: None | str | Unset = UNSET
    retirement_epoch: int | None | Unset = UNSET
    epoch: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    pool_id_bech_32: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        block_number: int | None | Unset
        if isinstance(self.block_number, Unset):
            block_number = UNSET
        else:
            block_number = self.block_number

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        cert_index: int | None | Unset
        if isinstance(self.cert_index, Unset):
            cert_index = UNSET
        else:
            cert_index = self.cert_index

        tx_index: int | None | Unset
        if isinstance(self.tx_index, Unset):
            tx_index = UNSET
        else:
            tx_index = self.tx_index

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        retirement_epoch: int | None | Unset
        if isinstance(self.retirement_epoch, Unset):
            retirement_epoch = UNSET
        else:
            retirement_epoch = self.retirement_epoch

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        pool_id_bech_32: None | str | Unset
        if isinstance(self.pool_id_bech_32, Unset):
            pool_id_bech_32 = UNSET
        else:
            pool_id_bech_32 = self.pool_id_bech_32

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if cert_index is not UNSET:
            field_dict["certIndex"] = cert_index
        if tx_index is not UNSET:
            field_dict["txIndex"] = tx_index
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if retirement_epoch is not UNSET:
            field_dict["retirementEpoch"] = retirement_epoch
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if pool_id_bech_32 is not UNSET:
            field_dict["poolIdBech32"] = pool_id_bech_32

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_number = _parse_block_number(d.pop("blockNumber", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_cert_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cert_index = _parse_cert_index(d.pop("certIndex", UNSET))

        def _parse_tx_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_index = _parse_tx_index(d.pop("txIndex", UNSET))

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_retirement_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retirement_epoch = _parse_retirement_epoch(d.pop("retirementEpoch", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("blockHash", UNSET))

        def _parse_pool_id_bech_32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id_bech_32 = _parse_pool_id_bech_32(d.pop("poolIdBech32", UNSET))

        pool_retirement = cls(
            block_number=block_number,
            block_time=block_time,
            tx_hash=tx_hash,
            cert_index=cert_index,
            tx_index=tx_index,
            pool_id=pool_id,
            retirement_epoch=retirement_epoch,
            epoch=epoch,
            slot=slot,
            block_hash=block_hash,
            pool_id_bech_32=pool_id_bech_32,
        )

        pool_retirement.additional_properties = d
        return pool_retirement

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
