from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PoolHistoryDto")


@_attrs_define
class PoolHistoryDto:
    """
    Attributes:
        margin (float | Unset):
        epoch_no (int | Unset):
        active_stake (int | Unset):
        active_stake_pct (float | Unset): The pool's share of total active stake for the epoch, as a PERCENT: 0.32 =
            0.32%.
        saturation_pct (float | Unset):
        block_cnt (int | Unset):
        delegator_cnt (int | Unset):
        fixed_cost (int | Unset):
        pool_fees (int | Unset):
        deleg_rewards (int | Unset):
        epoch_ros (float | Unset):
    """

    margin: float | Unset = UNSET
    epoch_no: int | Unset = UNSET
    active_stake: int | Unset = UNSET
    active_stake_pct: float | Unset = UNSET
    saturation_pct: float | Unset = UNSET
    block_cnt: int | Unset = UNSET
    delegator_cnt: int | Unset = UNSET
    fixed_cost: int | Unset = UNSET
    pool_fees: int | Unset = UNSET
    deleg_rewards: int | Unset = UNSET
    epoch_ros: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        margin = self.margin

        epoch_no = self.epoch_no

        active_stake = self.active_stake

        active_stake_pct = self.active_stake_pct

        saturation_pct = self.saturation_pct

        block_cnt = self.block_cnt

        delegator_cnt = self.delegator_cnt

        fixed_cost = self.fixed_cost

        pool_fees = self.pool_fees

        deleg_rewards = self.deleg_rewards

        epoch_ros = self.epoch_ros

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if margin is not UNSET:
            field_dict["margin"] = margin
        if epoch_no is not UNSET:
            field_dict["epoch_no"] = epoch_no
        if active_stake is not UNSET:
            field_dict["active_stake"] = active_stake
        if active_stake_pct is not UNSET:
            field_dict["active_stake_pct"] = active_stake_pct
        if saturation_pct is not UNSET:
            field_dict["saturation_pct"] = saturation_pct
        if block_cnt is not UNSET:
            field_dict["block_cnt"] = block_cnt
        if delegator_cnt is not UNSET:
            field_dict["delegator_cnt"] = delegator_cnt
        if fixed_cost is not UNSET:
            field_dict["fixed_cost"] = fixed_cost
        if pool_fees is not UNSET:
            field_dict["pool_fees"] = pool_fees
        if deleg_rewards is not UNSET:
            field_dict["deleg_rewards"] = deleg_rewards
        if epoch_ros is not UNSET:
            field_dict["epoch_ros"] = epoch_ros

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        margin = d.pop("margin", UNSET)

        epoch_no = d.pop("epoch_no", UNSET)

        active_stake = d.pop("active_stake", UNSET)

        active_stake_pct = d.pop("active_stake_pct", UNSET)

        saturation_pct = d.pop("saturation_pct", UNSET)

        block_cnt = d.pop("block_cnt", UNSET)

        delegator_cnt = d.pop("delegator_cnt", UNSET)

        fixed_cost = d.pop("fixed_cost", UNSET)

        pool_fees = d.pop("pool_fees", UNSET)

        deleg_rewards = d.pop("deleg_rewards", UNSET)

        epoch_ros = d.pop("epoch_ros", UNSET)

        pool_history_dto = cls(
            margin=margin,
            epoch_no=epoch_no,
            active_stake=active_stake,
            active_stake_pct=active_stake_pct,
            saturation_pct=saturation_pct,
            block_cnt=block_cnt,
            delegator_cnt=delegator_cnt,
            fixed_cost=fixed_cost,
            pool_fees=pool_fees,
            deleg_rewards=deleg_rewards,
            epoch_ros=epoch_ros,
        )

        pool_history_dto.additional_properties = d
        return pool_history_dto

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
