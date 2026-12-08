from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountInformationDto")


@_attrs_define
class AccountInformationDto:
    """
    Attributes:
        active (bool | None | Unset): Delegation state: whether this account currently has a standing delegation to a
            stake pool. NOT the same as `registered` — a registered stake key that has never delegated is active=false,
            registered=true. An account whose pool has since retired stays active=true, matching the standing delegation
            certificate. Null when the serving provider cannot determine it. Example: True.
        registered (bool | None | Unset): Registration state: whether this account's stake key is currently registered
            on chain. Independent of delegation — see `active`. Null when the serving provider cannot determine it. Example:
            True.
        active_epoch (int | Unset):
        controlled_amount (str | Unset):
        rewards_sum (str | Unset):
        reserves_sum (str | Unset):
        withdrawals_sum (str | Unset):
        treasury_sum (str | Unset):
        withdrawable_amount (str | Unset):
        pool_id (str | Unset):
        drep_id (str | Unset):
        stake_address (str | Unset):
        utxo_balance (str | Unset):
        deposit (str | Unset):
        proposal_refund (str | Unset):
    """

    active: bool | None | Unset = UNSET
    registered: bool | None | Unset = UNSET
    active_epoch: int | Unset = UNSET
    controlled_amount: str | Unset = UNSET
    rewards_sum: str | Unset = UNSET
    reserves_sum: str | Unset = UNSET
    withdrawals_sum: str | Unset = UNSET
    treasury_sum: str | Unset = UNSET
    withdrawable_amount: str | Unset = UNSET
    pool_id: str | Unset = UNSET
    drep_id: str | Unset = UNSET
    stake_address: str | Unset = UNSET
    utxo_balance: str | Unset = UNSET
    deposit: str | Unset = UNSET
    proposal_refund: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active: bool | None | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        else:
            active = self.active

        registered: bool | None | Unset
        if isinstance(self.registered, Unset):
            registered = UNSET
        else:
            registered = self.registered

        active_epoch = self.active_epoch

        controlled_amount = self.controlled_amount

        rewards_sum = self.rewards_sum

        reserves_sum = self.reserves_sum

        withdrawals_sum = self.withdrawals_sum

        treasury_sum = self.treasury_sum

        withdrawable_amount = self.withdrawable_amount

        pool_id = self.pool_id

        drep_id = self.drep_id

        stake_address = self.stake_address

        utxo_balance = self.utxo_balance

        deposit = self.deposit

        proposal_refund = self.proposal_refund

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if registered is not UNSET:
            field_dict["registered"] = registered
        if active_epoch is not UNSET:
            field_dict["activeEpoch"] = active_epoch
        if controlled_amount is not UNSET:
            field_dict["controlledAmount"] = controlled_amount
        if rewards_sum is not UNSET:
            field_dict["rewardsSum"] = rewards_sum
        if reserves_sum is not UNSET:
            field_dict["reservesSum"] = reserves_sum
        if withdrawals_sum is not UNSET:
            field_dict["withdrawalsSum"] = withdrawals_sum
        if treasury_sum is not UNSET:
            field_dict["treasurySum"] = treasury_sum
        if withdrawable_amount is not UNSET:
            field_dict["withdrawableAmount"] = withdrawable_amount
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if drep_id is not UNSET:
            field_dict["drepId"] = drep_id
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if utxo_balance is not UNSET:
            field_dict["utxoBalance"] = utxo_balance
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if proposal_refund is not UNSET:
            field_dict["proposalRefund"] = proposal_refund

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        def _parse_registered(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        registered = _parse_registered(d.pop("registered", UNSET))

        active_epoch = d.pop("activeEpoch", UNSET)

        controlled_amount = d.pop("controlledAmount", UNSET)

        rewards_sum = d.pop("rewardsSum", UNSET)

        reserves_sum = d.pop("reservesSum", UNSET)

        withdrawals_sum = d.pop("withdrawalsSum", UNSET)

        treasury_sum = d.pop("treasurySum", UNSET)

        withdrawable_amount = d.pop("withdrawableAmount", UNSET)

        pool_id = d.pop("poolId", UNSET)

        drep_id = d.pop("drepId", UNSET)

        stake_address = d.pop("stakeAddress", UNSET)

        utxo_balance = d.pop("utxoBalance", UNSET)

        deposit = d.pop("deposit", UNSET)

        proposal_refund = d.pop("proposalRefund", UNSET)

        account_information_dto = cls(
            active=active,
            registered=registered,
            active_epoch=active_epoch,
            controlled_amount=controlled_amount,
            rewards_sum=rewards_sum,
            reserves_sum=reserves_sum,
            withdrawals_sum=withdrawals_sum,
            treasury_sum=treasury_sum,
            withdrawable_amount=withdrawable_amount,
            pool_id=pool_id,
            drep_id=drep_id,
            stake_address=stake_address,
            utxo_balance=utxo_balance,
            deposit=deposit,
            proposal_refund=proposal_refund,
        )

        account_information_dto.additional_properties = d
        return account_information_dto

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
