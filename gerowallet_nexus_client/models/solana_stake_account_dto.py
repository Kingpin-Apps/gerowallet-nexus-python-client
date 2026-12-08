from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaStakeAccountDto")


@_attrs_define
class SolanaStakeAccountDto:
    """
    Attributes:
        address (None | str | Unset): The stake account's address
        state (None | str | Unset): uninitialized, initialized (not delegated), activating, active, deactivating or
            inactive
        role (None | str | Unset): staker, withdrawer or both: the authority the queried address holds over this account
        lamports (None | str | Unset): Account balance in lamports, decimal string
        rent_exempt_reserve (None | str | Unset): Lamports the account keeps to stay rent exempt, decimal string
        staker (None | str | Unset): Staker authority
        withdrawer (None | str | Unset): Withdrawer authority
        voter (None | str | Unset): Vote account the stake is delegated to; null when not delegated
        delegated_stake (None | str | Unset): Delegated lamports, decimal string; null when not delegated
        active_stake (None | str | Unset): Lamports earning rewards this epoch, decimal string
        activating_stake (None | str | Unset): Lamports still warming up, decimal string
        deactivating_stake (None | str | Unset): Lamports still cooling down, decimal string
        activation_epoch (int | None | Unset): Epoch the delegation started; null when not delegated
        deactivation_epoch (int | None | Unset): Epoch the deactivation started; null while not deactivated
        withdrawable_lamports (None | str | Unset): Lamports a Withdraw may take now, decimal string (the whole balance
            once nothing is staked; while cooling down, 10000 lamports less than the computed figure, against rounding
            differences)
        locked_up (bool | None | Unset): True while a lockup is in force (judged by Nexus's clock, which may differ from
            the cluster's by seconds): no withdrawal without its custodian
        lockup_unix_timestamp (int | None | Unset): Lockup end as Unix seconds; 0 when none
        lockup_epoch (int | None | Unset): Lockup end epoch; 0 when none
        lockup_custodian (None | str | Unset): Lockup custodian
    """

    address: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    role: None | str | Unset = UNSET
    lamports: None | str | Unset = UNSET
    rent_exempt_reserve: None | str | Unset = UNSET
    staker: None | str | Unset = UNSET
    withdrawer: None | str | Unset = UNSET
    voter: None | str | Unset = UNSET
    delegated_stake: None | str | Unset = UNSET
    active_stake: None | str | Unset = UNSET
    activating_stake: None | str | Unset = UNSET
    deactivating_stake: None | str | Unset = UNSET
    activation_epoch: int | None | Unset = UNSET
    deactivation_epoch: int | None | Unset = UNSET
    withdrawable_lamports: None | str | Unset = UNSET
    locked_up: bool | None | Unset = UNSET
    lockup_unix_timestamp: int | None | Unset = UNSET
    lockup_epoch: int | None | Unset = UNSET
    lockup_custodian: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        lamports: None | str | Unset
        if isinstance(self.lamports, Unset):
            lamports = UNSET
        else:
            lamports = self.lamports

        rent_exempt_reserve: None | str | Unset
        if isinstance(self.rent_exempt_reserve, Unset):
            rent_exempt_reserve = UNSET
        else:
            rent_exempt_reserve = self.rent_exempt_reserve

        staker: None | str | Unset
        if isinstance(self.staker, Unset):
            staker = UNSET
        else:
            staker = self.staker

        withdrawer: None | str | Unset
        if isinstance(self.withdrawer, Unset):
            withdrawer = UNSET
        else:
            withdrawer = self.withdrawer

        voter: None | str | Unset
        if isinstance(self.voter, Unset):
            voter = UNSET
        else:
            voter = self.voter

        delegated_stake: None | str | Unset
        if isinstance(self.delegated_stake, Unset):
            delegated_stake = UNSET
        else:
            delegated_stake = self.delegated_stake

        active_stake: None | str | Unset
        if isinstance(self.active_stake, Unset):
            active_stake = UNSET
        else:
            active_stake = self.active_stake

        activating_stake: None | str | Unset
        if isinstance(self.activating_stake, Unset):
            activating_stake = UNSET
        else:
            activating_stake = self.activating_stake

        deactivating_stake: None | str | Unset
        if isinstance(self.deactivating_stake, Unset):
            deactivating_stake = UNSET
        else:
            deactivating_stake = self.deactivating_stake

        activation_epoch: int | None | Unset
        if isinstance(self.activation_epoch, Unset):
            activation_epoch = UNSET
        else:
            activation_epoch = self.activation_epoch

        deactivation_epoch: int | None | Unset
        if isinstance(self.deactivation_epoch, Unset):
            deactivation_epoch = UNSET
        else:
            deactivation_epoch = self.deactivation_epoch

        withdrawable_lamports: None | str | Unset
        if isinstance(self.withdrawable_lamports, Unset):
            withdrawable_lamports = UNSET
        else:
            withdrawable_lamports = self.withdrawable_lamports

        locked_up: bool | None | Unset
        if isinstance(self.locked_up, Unset):
            locked_up = UNSET
        else:
            locked_up = self.locked_up

        lockup_unix_timestamp: int | None | Unset
        if isinstance(self.lockup_unix_timestamp, Unset):
            lockup_unix_timestamp = UNSET
        else:
            lockup_unix_timestamp = self.lockup_unix_timestamp

        lockup_epoch: int | None | Unset
        if isinstance(self.lockup_epoch, Unset):
            lockup_epoch = UNSET
        else:
            lockup_epoch = self.lockup_epoch

        lockup_custodian: None | str | Unset
        if isinstance(self.lockup_custodian, Unset):
            lockup_custodian = UNSET
        else:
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

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))

        def _parse_lamports(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lamports = _parse_lamports(d.pop("lamports", UNSET))

        def _parse_rent_exempt_reserve(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rent_exempt_reserve = _parse_rent_exempt_reserve(d.pop("rentExemptReserve", UNSET))

        def _parse_staker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        staker = _parse_staker(d.pop("staker", UNSET))

        def _parse_withdrawer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        withdrawer = _parse_withdrawer(d.pop("withdrawer", UNSET))

        def _parse_voter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        voter = _parse_voter(d.pop("voter", UNSET))

        def _parse_delegated_stake(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delegated_stake = _parse_delegated_stake(d.pop("delegatedStake", UNSET))

        def _parse_active_stake(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        active_stake = _parse_active_stake(d.pop("activeStake", UNSET))

        def _parse_activating_stake(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activating_stake = _parse_activating_stake(d.pop("activatingStake", UNSET))

        def _parse_deactivating_stake(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deactivating_stake = _parse_deactivating_stake(d.pop("deactivatingStake", UNSET))

        def _parse_activation_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        activation_epoch = _parse_activation_epoch(d.pop("activationEpoch", UNSET))

        def _parse_deactivation_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        deactivation_epoch = _parse_deactivation_epoch(d.pop("deactivationEpoch", UNSET))

        def _parse_withdrawable_lamports(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        withdrawable_lamports = _parse_withdrawable_lamports(d.pop("withdrawableLamports", UNSET))

        def _parse_locked_up(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        locked_up = _parse_locked_up(d.pop("lockedUp", UNSET))

        def _parse_lockup_unix_timestamp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lockup_unix_timestamp = _parse_lockup_unix_timestamp(d.pop("lockupUnixTimestamp", UNSET))

        def _parse_lockup_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lockup_epoch = _parse_lockup_epoch(d.pop("lockupEpoch", UNSET))

        def _parse_lockup_custodian(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lockup_custodian = _parse_lockup_custodian(d.pop("lockupCustodian", UNSET))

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
