from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PoolHistoryDto")


@_attrs_define
class PoolHistoryDto:
    """
    Attributes:
        margin (float | None | Unset):
        epoch_no (int | None | Unset):
        active_stake (int | None | Unset):
        active_stake_pct (float | None | Unset): The pool's share of total active stake for the epoch, as a PERCENT:
            0.32 = 0.32%.
        saturation_pct (float | None | Unset):
        block_cnt (int | None | Unset):
        delegator_cnt (int | None | Unset):
        fixed_cost (int | None | Unset):
        pool_fees (int | None | Unset):
        deleg_rewards (int | None | Unset):
        epoch_ros (float | None | Unset):
    """

    margin: float | None | Unset = UNSET
    epoch_no: int | None | Unset = UNSET
    active_stake: int | None | Unset = UNSET
    active_stake_pct: float | None | Unset = UNSET
    saturation_pct: float | None | Unset = UNSET
    block_cnt: int | None | Unset = UNSET
    delegator_cnt: int | None | Unset = UNSET
    fixed_cost: int | None | Unset = UNSET
    pool_fees: int | None | Unset = UNSET
    deleg_rewards: int | None | Unset = UNSET
    epoch_ros: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        margin: float | None | Unset
        if isinstance(self.margin, Unset):
            margin = UNSET
        else:
            margin = self.margin

        epoch_no: int | None | Unset
        if isinstance(self.epoch_no, Unset):
            epoch_no = UNSET
        else:
            epoch_no = self.epoch_no

        active_stake: int | None | Unset
        if isinstance(self.active_stake, Unset):
            active_stake = UNSET
        else:
            active_stake = self.active_stake

        active_stake_pct: float | None | Unset
        if isinstance(self.active_stake_pct, Unset):
            active_stake_pct = UNSET
        else:
            active_stake_pct = self.active_stake_pct

        saturation_pct: float | None | Unset
        if isinstance(self.saturation_pct, Unset):
            saturation_pct = UNSET
        else:
            saturation_pct = self.saturation_pct

        block_cnt: int | None | Unset
        if isinstance(self.block_cnt, Unset):
            block_cnt = UNSET
        else:
            block_cnt = self.block_cnt

        delegator_cnt: int | None | Unset
        if isinstance(self.delegator_cnt, Unset):
            delegator_cnt = UNSET
        else:
            delegator_cnt = self.delegator_cnt

        fixed_cost: int | None | Unset
        if isinstance(self.fixed_cost, Unset):
            fixed_cost = UNSET
        else:
            fixed_cost = self.fixed_cost

        pool_fees: int | None | Unset
        if isinstance(self.pool_fees, Unset):
            pool_fees = UNSET
        else:
            pool_fees = self.pool_fees

        deleg_rewards: int | None | Unset
        if isinstance(self.deleg_rewards, Unset):
            deleg_rewards = UNSET
        else:
            deleg_rewards = self.deleg_rewards

        epoch_ros: float | None | Unset
        if isinstance(self.epoch_ros, Unset):
            epoch_ros = UNSET
        else:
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

        def _parse_margin(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin = _parse_margin(d.pop("margin", UNSET))

        def _parse_epoch_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch_no = _parse_epoch_no(d.pop("epoch_no", UNSET))

        def _parse_active_stake(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        active_stake = _parse_active_stake(d.pop("active_stake", UNSET))

        def _parse_active_stake_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        active_stake_pct = _parse_active_stake_pct(d.pop("active_stake_pct", UNSET))

        def _parse_saturation_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        saturation_pct = _parse_saturation_pct(d.pop("saturation_pct", UNSET))

        def _parse_block_cnt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_cnt = _parse_block_cnt(d.pop("block_cnt", UNSET))

        def _parse_delegator_cnt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        delegator_cnt = _parse_delegator_cnt(d.pop("delegator_cnt", UNSET))

        def _parse_fixed_cost(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fixed_cost = _parse_fixed_cost(d.pop("fixed_cost", UNSET))

        def _parse_pool_fees(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pool_fees = _parse_pool_fees(d.pop("pool_fees", UNSET))

        def _parse_deleg_rewards(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        deleg_rewards = _parse_deleg_rewards(d.pop("deleg_rewards", UNSET))

        def _parse_epoch_ros(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        epoch_ros = _parse_epoch_ros(d.pop("epoch_ros", UNSET))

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
