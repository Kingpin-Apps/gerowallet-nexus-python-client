from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.asset_mint_dto_action import AssetMintDtoAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetMintDto")


@_attrs_define
class AssetMintDto:
    """A mint or burn event

    Attributes:
        action (AssetMintDtoAction | Unset): Whether the transaction increased or decreased supply Example: MINT.
        quantity (None | str | Unset): Signed change in supply. Positive for a mint, negative for a burn. A string to
            avoid precision loss on large supplies. Example: 76715880000.
        unit (None | str | Unset): Asset unit (policy id + hex asset name) the event applies to Example:
            279c909f348e533da5808898f87f9a14bb2c3dfbbacccd631d927a3f534e454b.
        tx_hash (None | str | Unset): Transaction carrying the mint or burn Example:
            bda114e910c35292c8941a902b0d8854f1998f5c557b3f124ebf15e25d26fadf.
        slot (int | None | Unset): Absolute slot of that transaction Example: 90914122.
        block_height (int | None | Unset): Height of the block containing the transaction Example: 9384756.
        block_time (int | None | Unset): Unix time of that block, in seconds Example: 1700000000.
        epoch (int | None | Unset): Epoch of that block Example: 450.
    """

    action: AssetMintDtoAction | Unset = UNSET
    quantity: None | str | Unset = UNSET
    unit: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_height: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    epoch: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value

        quantity: None | str | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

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

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit is not UNSET:
            field_dict["unit"] = unit
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if epoch is not UNSET:
            field_dict["epoch"] = epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: AssetMintDtoAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = AssetMintDtoAction(_action)

        def _parse_quantity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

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

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        asset_mint_dto = cls(
            action=action,
            quantity=quantity,
            unit=unit,
            tx_hash=tx_hash,
            slot=slot,
            block_height=block_height,
            block_time=block_time,
            epoch=epoch,
        )

        asset_mint_dto.additional_properties = d
        return asset_mint_dto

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
