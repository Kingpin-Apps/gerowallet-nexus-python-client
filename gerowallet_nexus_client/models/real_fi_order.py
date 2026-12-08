from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiOrder")


@_attrs_define
class RealFiOrder:
    """A RealFi order and its settlement status

    Attributes:
        tx_hash (str | Unset): Transaction that created the order
        output_index (int | Unset): Output index of the order UTxO
        action (str | Unset): Mint | Redeem | Stake | Unstake | Deposit | Withdraw | DirectMint | DirectBurn
        status (str | Unset): Open | Validating | Executed | Canceled | Invalidated | InvalidMinReceived
        amount (str | Unset): Order amount, smallest unit
        slot (str | Unset): Slot the order was created at
        unlock_slot (str | Unset): Unstake only: the slot the timelock opens at. Required to build the claim.
        mature_slot (str | Unset): Unstake only: the slot the cooldown matures at
        result_tx_hash (str | Unset): Output produced once Executed or Canceled — the claim spends this
        result_output_index (int | Unset): Output index of resultUtxo
        claim_tx_hash (str | Unset): Set once an unstake's cooldown output has been claimed
        result_amount (str | Unset): Unstake only, executed and unclaimed: USDr held in the timelock, smallest unit.
            Absent when it could not be read. Example: 5168241487.
        needs_action (bool | Unset): True when the owner must act: the operator will not clear this by itself
    """

    tx_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    action: str | Unset = UNSET
    status: str | Unset = UNSET
    amount: str | Unset = UNSET
    slot: str | Unset = UNSET
    unlock_slot: str | Unset = UNSET
    mature_slot: str | Unset = UNSET
    result_tx_hash: str | Unset = UNSET
    result_output_index: int | Unset = UNSET
    claim_tx_hash: str | Unset = UNSET
    result_amount: str | Unset = UNSET
    needs_action: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        output_index = self.output_index

        action = self.action

        status = self.status

        amount = self.amount

        slot = self.slot

        unlock_slot = self.unlock_slot

        mature_slot = self.mature_slot

        result_tx_hash = self.result_tx_hash

        result_output_index = self.result_output_index

        claim_tx_hash = self.claim_tx_hash

        result_amount = self.result_amount

        needs_action = self.needs_action

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if output_index is not UNSET:
            field_dict["outputIndex"] = output_index
        if action is not UNSET:
            field_dict["action"] = action
        if status is not UNSET:
            field_dict["status"] = status
        if amount is not UNSET:
            field_dict["amount"] = amount
        if slot is not UNSET:
            field_dict["slot"] = slot
        if unlock_slot is not UNSET:
            field_dict["unlockSlot"] = unlock_slot
        if mature_slot is not UNSET:
            field_dict["matureSlot"] = mature_slot
        if result_tx_hash is not UNSET:
            field_dict["resultTxHash"] = result_tx_hash
        if result_output_index is not UNSET:
            field_dict["resultOutputIndex"] = result_output_index
        if claim_tx_hash is not UNSET:
            field_dict["claimTxHash"] = claim_tx_hash
        if result_amount is not UNSET:
            field_dict["resultAmount"] = result_amount
        if needs_action is not UNSET:
            field_dict["needsAction"] = needs_action

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        output_index = d.pop("outputIndex", UNSET)

        action = d.pop("action", UNSET)

        status = d.pop("status", UNSET)

        amount = d.pop("amount", UNSET)

        slot = d.pop("slot", UNSET)

        unlock_slot = d.pop("unlockSlot", UNSET)

        mature_slot = d.pop("matureSlot", UNSET)

        result_tx_hash = d.pop("resultTxHash", UNSET)

        result_output_index = d.pop("resultOutputIndex", UNSET)

        claim_tx_hash = d.pop("claimTxHash", UNSET)

        result_amount = d.pop("resultAmount", UNSET)

        needs_action = d.pop("needsAction", UNSET)

        real_fi_order = cls(
            tx_hash=tx_hash,
            output_index=output_index,
            action=action,
            status=status,
            amount=amount,
            slot=slot,
            unlock_slot=unlock_slot,
            mature_slot=mature_slot,
            result_tx_hash=result_tx_hash,
            result_output_index=result_output_index,
            claim_tx_hash=claim_tx_hash,
            result_amount=result_amount,
            needs_action=needs_action,
        )

        real_fi_order.additional_properties = d
        return real_fi_order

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
