from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Reward")


@_attrs_define
class Reward:
    """
    Attributes:
        earned_epoch (int | None | Unset): The epoch the reward was earned in
        spendable_epoch (int | None | Unset): The epoch it landed in the reward account
        reward_type (None | str | Unset): member, leader, refund, ... as the chain records it
        pool_id (None | str | Unset): The pool it came from, or null
    """

    earned_epoch: int | None | Unset = UNSET
    spendable_epoch: int | None | Unset = UNSET
    reward_type: None | str | Unset = UNSET
    pool_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        earned_epoch: int | None | Unset
        if isinstance(self.earned_epoch, Unset):
            earned_epoch = UNSET
        else:
            earned_epoch = self.earned_epoch

        spendable_epoch: int | None | Unset
        if isinstance(self.spendable_epoch, Unset):
            spendable_epoch = UNSET
        else:
            spendable_epoch = self.spendable_epoch

        reward_type: None | str | Unset
        if isinstance(self.reward_type, Unset):
            reward_type = UNSET
        else:
            reward_type = self.reward_type

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if earned_epoch is not UNSET:
            field_dict["earnedEpoch"] = earned_epoch
        if spendable_epoch is not UNSET:
            field_dict["spendableEpoch"] = spendable_epoch
        if reward_type is not UNSET:
            field_dict["rewardType"] = reward_type
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_earned_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        earned_epoch = _parse_earned_epoch(d.pop("earnedEpoch", UNSET))

        def _parse_spendable_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spendable_epoch = _parse_spendable_epoch(d.pop("spendableEpoch", UNSET))

        def _parse_reward_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reward_type = _parse_reward_type(d.pop("rewardType", UNSET))

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        reward = cls(
            earned_epoch=earned_epoch,
            spendable_epoch=spendable_epoch,
            reward_type=reward_type,
            pool_id=pool_id,
        )

        reward.additional_properties = d
        return reward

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
