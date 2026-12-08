from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiOrder")


@_attrs_define
class RealFiOrder:
    """A RealFi order and its settlement status

    Attributes:
        tx_hash (None | str | Unset): Transaction that created the order
        output_index (int | None | Unset): Output index of the order UTxO
        action (None | str | Unset): Mint | Redeem | Stake | Unstake | Deposit | Withdraw | DirectMint | DirectBurn
        status (None | str | Unset): Open | Validating | Executed | Canceled | Invalidated | InvalidMinReceived
        amount (None | str | Unset): Order amount, smallest unit
        slot (None | str | Unset): Slot the order was created at
        unlock_slot (None | str | Unset): Unstake only: the slot the timelock opens at. Required to build the claim.
        mature_slot (None | str | Unset): Unstake only: the slot the cooldown matures at
        result_tx_hash (None | str | Unset): Output produced once Executed or Canceled — the claim spends this
        result_output_index (int | None | Unset): Output index of resultUtxo
        claim_tx_hash (None | str | Unset): Set once an unstake's cooldown output has been claimed
        result_amount (None | str | Unset): Unstake only, executed and unclaimed: USDr held in the timelock, smallest
            unit. Absent when it could not be read. Example: 5168241487.
        needs_action (bool | None | Unset): True when the owner must act: the operator will not clear this by itself
    """

    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    action: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    slot: None | str | Unset = UNSET
    unlock_slot: None | str | Unset = UNSET
    mature_slot: None | str | Unset = UNSET
    result_tx_hash: None | str | Unset = UNSET
    result_output_index: int | None | Unset = UNSET
    claim_tx_hash: None | str | Unset = UNSET
    result_amount: None | str | Unset = UNSET
    needs_action: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        output_index: int | None | Unset
        if isinstance(self.output_index, Unset):
            output_index = UNSET
        else:
            output_index = self.output_index

        action: None | str | Unset
        if isinstance(self.action, Unset):
            action = UNSET
        else:
            action = self.action

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        slot: None | str | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        unlock_slot: None | str | Unset
        if isinstance(self.unlock_slot, Unset):
            unlock_slot = UNSET
        else:
            unlock_slot = self.unlock_slot

        mature_slot: None | str | Unset
        if isinstance(self.mature_slot, Unset):
            mature_slot = UNSET
        else:
            mature_slot = self.mature_slot

        result_tx_hash: None | str | Unset
        if isinstance(self.result_tx_hash, Unset):
            result_tx_hash = UNSET
        else:
            result_tx_hash = self.result_tx_hash

        result_output_index: int | None | Unset
        if isinstance(self.result_output_index, Unset):
            result_output_index = UNSET
        else:
            result_output_index = self.result_output_index

        claim_tx_hash: None | str | Unset
        if isinstance(self.claim_tx_hash, Unset):
            claim_tx_hash = UNSET
        else:
            claim_tx_hash = self.claim_tx_hash

        result_amount: None | str | Unset
        if isinstance(self.result_amount, Unset):
            result_amount = UNSET
        else:
            result_amount = self.result_amount

        needs_action: bool | None | Unset
        if isinstance(self.needs_action, Unset):
            needs_action = UNSET
        else:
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

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_index = _parse_output_index(d.pop("outputIndex", UNSET))

        def _parse_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        action = _parse_action(d.pop("action", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_slot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_unlock_slot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unlock_slot = _parse_unlock_slot(d.pop("unlockSlot", UNSET))

        def _parse_mature_slot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mature_slot = _parse_mature_slot(d.pop("matureSlot", UNSET))

        def _parse_result_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_tx_hash = _parse_result_tx_hash(d.pop("resultTxHash", UNSET))

        def _parse_result_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        result_output_index = _parse_result_output_index(d.pop("resultOutputIndex", UNSET))

        def _parse_claim_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        claim_tx_hash = _parse_claim_tx_hash(d.pop("claimTxHash", UNSET))

        def _parse_result_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_amount = _parse_result_amount(d.pop("resultAmount", UNSET))

        def _parse_needs_action(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        needs_action = _parse_needs_action(d.pop("needsAction", UNSET))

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
