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
        active_epoch (int | None | Unset):
        controlled_amount (None | str | Unset):
        rewards_sum (None | str | Unset):
        reserves_sum (None | str | Unset):
        withdrawals_sum (None | str | Unset):
        treasury_sum (None | str | Unset):
        withdrawable_amount (None | str | Unset):
        pool_id (None | str | Unset):
        drep_id (None | str | Unset):
        stake_address (None | str | Unset):
        utxo_balance (None | str | Unset):
        deposit (None | str | Unset):
        proposal_refund (None | str | Unset):
    """

    active: bool | None | Unset = UNSET
    registered: bool | None | Unset = UNSET
    active_epoch: int | None | Unset = UNSET
    controlled_amount: None | str | Unset = UNSET
    rewards_sum: None | str | Unset = UNSET
    reserves_sum: None | str | Unset = UNSET
    withdrawals_sum: None | str | Unset = UNSET
    treasury_sum: None | str | Unset = UNSET
    withdrawable_amount: None | str | Unset = UNSET
    pool_id: None | str | Unset = UNSET
    drep_id: None | str | Unset = UNSET
    stake_address: None | str | Unset = UNSET
    utxo_balance: None | str | Unset = UNSET
    deposit: None | str | Unset = UNSET
    proposal_refund: None | str | Unset = UNSET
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

        active_epoch: int | None | Unset
        if isinstance(self.active_epoch, Unset):
            active_epoch = UNSET
        else:
            active_epoch = self.active_epoch

        controlled_amount: None | str | Unset
        if isinstance(self.controlled_amount, Unset):
            controlled_amount = UNSET
        else:
            controlled_amount = self.controlled_amount

        rewards_sum: None | str | Unset
        if isinstance(self.rewards_sum, Unset):
            rewards_sum = UNSET
        else:
            rewards_sum = self.rewards_sum

        reserves_sum: None | str | Unset
        if isinstance(self.reserves_sum, Unset):
            reserves_sum = UNSET
        else:
            reserves_sum = self.reserves_sum

        withdrawals_sum: None | str | Unset
        if isinstance(self.withdrawals_sum, Unset):
            withdrawals_sum = UNSET
        else:
            withdrawals_sum = self.withdrawals_sum

        treasury_sum: None | str | Unset
        if isinstance(self.treasury_sum, Unset):
            treasury_sum = UNSET
        else:
            treasury_sum = self.treasury_sum

        withdrawable_amount: None | str | Unset
        if isinstance(self.withdrawable_amount, Unset):
            withdrawable_amount = UNSET
        else:
            withdrawable_amount = self.withdrawable_amount

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        drep_id: None | str | Unset
        if isinstance(self.drep_id, Unset):
            drep_id = UNSET
        else:
            drep_id = self.drep_id

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        utxo_balance: None | str | Unset
        if isinstance(self.utxo_balance, Unset):
            utxo_balance = UNSET
        else:
            utxo_balance = self.utxo_balance

        deposit: None | str | Unset
        if isinstance(self.deposit, Unset):
            deposit = UNSET
        else:
            deposit = self.deposit

        proposal_refund: None | str | Unset
        if isinstance(self.proposal_refund, Unset):
            proposal_refund = UNSET
        else:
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

        def _parse_active_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        active_epoch = _parse_active_epoch(d.pop("activeEpoch", UNSET))

        def _parse_controlled_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        controlled_amount = _parse_controlled_amount(d.pop("controlledAmount", UNSET))

        def _parse_rewards_sum(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rewards_sum = _parse_rewards_sum(d.pop("rewardsSum", UNSET))

        def _parse_reserves_sum(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reserves_sum = _parse_reserves_sum(d.pop("reservesSum", UNSET))

        def _parse_withdrawals_sum(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        withdrawals_sum = _parse_withdrawals_sum(d.pop("withdrawalsSum", UNSET))

        def _parse_treasury_sum(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        treasury_sum = _parse_treasury_sum(d.pop("treasurySum", UNSET))

        def _parse_withdrawable_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        withdrawable_amount = _parse_withdrawable_amount(d.pop("withdrawableAmount", UNSET))

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_drep_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        drep_id = _parse_drep_id(d.pop("drepId", UNSET))

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_utxo_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        utxo_balance = _parse_utxo_balance(d.pop("utxoBalance", UNSET))

        def _parse_deposit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deposit = _parse_deposit(d.pop("deposit", UNSET))

        def _parse_proposal_refund(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        proposal_refund = _parse_proposal_refund(d.pop("proposalRefund", UNSET))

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
