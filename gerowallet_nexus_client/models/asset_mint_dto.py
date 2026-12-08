from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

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
        quantity (str | Unset): Signed change in supply. Positive for a mint, negative for a burn. A string to avoid
            precision loss on large supplies. Example: 76715880000.
        unit (str | Unset): Asset unit (policy id + hex asset name) the event applies to Example:
            279c909f348e533da5808898f87f9a14bb2c3dfbbacccd631d927a3f534e454b.
        tx_hash (str | Unset): Transaction carrying the mint or burn Example:
            bda114e910c35292c8941a902b0d8854f1998f5c557b3f124ebf15e25d26fadf.
        slot (int | Unset): Absolute slot of that transaction Example: 90914122.
        block_height (int | Unset): Height of the block containing the transaction Example: 9384756.
        block_time (int | Unset): Unix time of that block, in seconds Example: 1700000000.
        epoch (int | Unset): Epoch of that block Example: 450.
    """

    action: AssetMintDtoAction | Unset = UNSET
    quantity: str | Unset = UNSET
    unit: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    slot: int | Unset = UNSET
    block_height: int | Unset = UNSET
    block_time: int | Unset = UNSET
    epoch: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value

        quantity = self.quantity

        unit = self.unit

        tx_hash = self.tx_hash

        slot = self.slot

        block_height = self.block_height

        block_time = self.block_time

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

        quantity = d.pop("quantity", UNSET)

        unit = d.pop("unit", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        slot = d.pop("slot", UNSET)

        block_height = d.pop("blockHeight", UNSET)

        block_time = d.pop("blockTime", UNSET)

        epoch = d.pop("epoch", UNSET)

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
