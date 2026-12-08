from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaChainTipDto")


@_attrs_define
class SolanaChainTipDto:
    """Solana chain tip (commitment: confirmed)

    Attributes:
        slot (int | None | Unset):  Example: 312345678.
        block_height (int | None | Unset):  Example: 290123456.
        blockhash (None | str | Unset): Latest blockhash, usable as a transaction's recent blockhash
        last_valid_block_height (int | None | Unset): Last block height at which a transaction using this blockhash is
            valid
    """

    slot: int | None | Unset = UNSET
    block_height: int | None | Unset = UNSET
    blockhash: None | str | Unset = UNSET
    last_valid_block_height: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        block_height: int | None | Unset
        if isinstance(self.block_height, Unset):
            block_height = UNSET
        else:
            block_height = self.block_height

        blockhash: None | str | Unset
        if isinstance(self.blockhash, Unset):
            blockhash = UNSET
        else:
            blockhash = self.blockhash

        last_valid_block_height: int | None | Unset
        if isinstance(self.last_valid_block_height, Unset):
            last_valid_block_height = UNSET
        else:
            last_valid_block_height = self.last_valid_block_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if blockhash is not UNSET:
            field_dict["blockhash"] = blockhash
        if last_valid_block_height is not UNSET:
            field_dict["lastValidBlockHeight"] = last_valid_block_height

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_height = _parse_block_height(d.pop("blockHeight", UNSET))

        def _parse_blockhash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        blockhash = _parse_blockhash(d.pop("blockhash", UNSET))

        def _parse_last_valid_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_valid_block_height = _parse_last_valid_block_height(d.pop("lastValidBlockHeight", UNSET))

        solana_chain_tip_dto = cls(
            slot=slot,
            block_height=block_height,
            blockhash=blockhash,
            last_valid_block_height=last_valid_block_height,
        )

        solana_chain_tip_dto.additional_properties = d
        return solana_chain_tip_dto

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
