from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaStakeAccountDto")


@_attrs_define
class SolanaStakeAccountDto:
    """
    Attributes:
        address (str | Unset): The stake account's address
        state (str | Unset): uninitialized, initialized (not delegated), activating, active, deactivating or inactive
        role (str | Unset): staker, withdrawer or both: the authority the queried address holds over this account
        lamports (str | Unset): Account balance in lamports, decimal string
        rent_exempt_reserve (str | Unset): Lamports the account keeps to stay rent exempt, decimal string
        staker (str | Unset): Staker authority
        withdrawer (str | Unset): Withdrawer authority
        voter (str | Unset): Vote account the stake is delegated to; null when not delegated
        delegated_stake (str | Unset): Delegated lamports, decimal string; null when not delegated
        active_stake (str | Unset): Lamports earning rewards this epoch, decimal string
        activating_stake (str | Unset): Lamports still warming up, decimal string
        deactivating_stake (str | Unset): Lamports still cooling down, decimal string
        activation_epoch (int | Unset): Epoch the delegation started; null when not delegated
        deactivation_epoch (int | Unset): Epoch the deactivation started; null while not deactivated
        withdrawable_lamports (str | Unset): Lamports a Withdraw may take now, decimal string (the whole balance once
            nothing is staked; while cooling down, 10000 lamports less than the computed figure, against rounding
            differences)
        locked_up (bool | Unset): True while a lockup is in force (judged by Nexus's clock, which may differ from the
            cluster's by seconds): no withdrawal without its custodian
        lockup_unix_timestamp (int | Unset): Lockup end as Unix seconds; 0 when none
        lockup_epoch (int | Unset): Lockup end epoch; 0 when none
        lockup_custodian (str | Unset): Lockup custodian
    """

    address: str | Unset = UNSET
    state: str | Unset = UNSET
    role: str | Unset = UNSET
    lamports: str | Unset = UNSET
    rent_exempt_reserve: str | Unset = UNSET
    staker: str | Unset = UNSET
    withdrawer: str | Unset = UNSET
    voter: str | Unset = UNSET
    delegated_stake: str | Unset = UNSET
    active_stake: str | Unset = UNSET
    activating_stake: str | Unset = UNSET
    deactivating_stake: str | Unset = UNSET
    activation_epoch: int | Unset = UNSET
    deactivation_epoch: int | Unset = UNSET
    withdrawable_lamports: str | Unset = UNSET
    locked_up: bool | Unset = UNSET
    lockup_unix_timestamp: int | Unset = UNSET
    lockup_epoch: int | Unset = UNSET
    lockup_custodian: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        state = self.state

        role = self.role

        lamports = self.lamports

        rent_exempt_reserve = self.rent_exempt_reserve

        staker = self.staker

        withdrawer = self.withdrawer

        voter = self.voter

        delegated_stake = self.delegated_stake

        active_stake = self.active_stake

        activating_stake = self.activating_stake

        deactivating_stake = self.deactivating_stake

        activation_epoch = self.activation_epoch

        deactivation_epoch = self.deactivation_epoch

        withdrawable_lamports = self.withdrawable_lamports

        locked_up = self.locked_up

        lockup_unix_timestamp = self.lockup_unix_timestamp

        lockup_epoch = self.lockup_epoch

        lockup_custodian = self.lockup_custodian

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if state is not UNSET:
            field_dict["state"] = state
        if role is not UNSET:
            field_dict["role"] = role
        if lamports is not UNSET:
            field_dict["lamports"] = lamports
        if rent_exempt_reserve is not UNSET:
            field_dict["rentExemptReserve"] = rent_exempt_reserve
        if staker is not UNSET:
            field_dict["staker"] = staker
        if withdrawer is not UNSET:
            field_dict["withdrawer"] = withdrawer
        if voter is not UNSET:
            field_dict["voter"] = voter
        if delegated_stake is not UNSET:
            field_dict["delegatedStake"] = delegated_stake
        if active_stake is not UNSET:
            field_dict["activeStake"] = active_stake
        if activating_stake is not UNSET:
            field_dict["activatingStake"] = activating_stake
        if deactivating_stake is not UNSET:
            field_dict["deactivatingStake"] = deactivating_stake
        if activation_epoch is not UNSET:
            field_dict["activationEpoch"] = activation_epoch
        if deactivation_epoch is not UNSET:
            field_dict["deactivationEpoch"] = deactivation_epoch
        if withdrawable_lamports is not UNSET:
            field_dict["withdrawableLamports"] = withdrawable_lamports
        if locked_up is not UNSET:
            field_dict["lockedUp"] = locked_up
        if lockup_unix_timestamp is not UNSET:
            field_dict["lockupUnixTimestamp"] = lockup_unix_timestamp
        if lockup_epoch is not UNSET:
            field_dict["lockupEpoch"] = lockup_epoch
        if lockup_custodian is not UNSET:
            field_dict["lockupCustodian"] = lockup_custodian

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address = d.pop("address", UNSET)

        state = d.pop("state", UNSET)

        role = d.pop("role", UNSET)

        lamports = d.pop("lamports", UNSET)

        rent_exempt_reserve = d.pop("rentExemptReserve", UNSET)

        staker = d.pop("staker", UNSET)

        withdrawer = d.pop("withdrawer", UNSET)

        voter = d.pop("voter", UNSET)

        delegated_stake = d.pop("delegatedStake", UNSET)

        active_stake = d.pop("activeStake", UNSET)

        activating_stake = d.pop("activatingStake", UNSET)

        deactivating_stake = d.pop("deactivatingStake", UNSET)

        activation_epoch = d.pop("activationEpoch", UNSET)

        deactivation_epoch = d.pop("deactivationEpoch", UNSET)

        withdrawable_lamports = d.pop("withdrawableLamports", UNSET)

        locked_up = d.pop("lockedUp", UNSET)

        lockup_unix_timestamp = d.pop("lockupUnixTimestamp", UNSET)

        lockup_epoch = d.pop("lockupEpoch", UNSET)

        lockup_custodian = d.pop("lockupCustodian", UNSET)

        solana_stake_account_dto = cls(
            address=address,
            state=state,
            role=role,
            lamports=lamports,
            rent_exempt_reserve=rent_exempt_reserve,
            staker=staker,
            withdrawer=withdrawer,
            voter=voter,
            delegated_stake=delegated_stake,
            active_stake=active_stake,
            activating_stake=activating_stake,
            deactivating_stake=deactivating_stake,
            activation_epoch=activation_epoch,
            deactivation_epoch=deactivation_epoch,
            withdrawable_lamports=withdrawable_lamports,
            locked_up=locked_up,
            lockup_unix_timestamp=lockup_unix_timestamp,
            lockup_epoch=lockup_epoch,
            lockup_custodian=lockup_custodian,
        )

        solana_stake_account_dto.additional_properties = d
        return solana_stake_account_dto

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
