from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PoolDelegatorDto")


@_attrs_define
class PoolDelegatorDto:
    """A stake account delegating to the pool, with its stake (current on a live page, at the snapshot epoch otherwise)

    Attributes:
        stake_address (str | Unset): Bech32 stake address of the delegating account Example:
            stake1ux4vspfvwuus9uwyp5p3f0ky7a30jq5j80jxse0fr7pa56sgn8kha.
        live_stake (str | Unset): Stake in lovelace, as a string to avoid precision loss. Live page: the account's
            current UTxO stake plus unwithdrawn rewards. Snapshot page: its stake at the snapshot epoch Example:
            1137959159981411.
    """

    stake_address: str | Unset = UNSET
    live_stake: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        live_stake = self.live_stake

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if live_stake is not UNSET:
            field_dict["liveStake"] = live_stake

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stake_address = d.pop("stakeAddress", UNSET)

        live_stake = d.pop("liveStake", UNSET)

        pool_delegator_dto = cls(
            stake_address=stake_address,
            live_stake=live_stake,
        )

        pool_delegator_dto.additional_properties = d
        return pool_delegator_dto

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
