from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiReferrals")


@_attrs_define
class RealFiReferrals:
    """A wallet's referral code and what it has earned

    Attributes:
        code (None | str | Unset): The wallet's own referral code; null until one is issued
        created_at (None | str | Unset): When the code was issued
        invited_count (int | None | Unset): Number of wallets invited Example: 14.
        reward_points (float | None | Unset): Points earned from referees Example: 8400.
    """

    code: None | str | Unset = UNSET
    created_at: None | str | Unset = UNSET
    invited_count: int | None | Unset = UNSET
    reward_points: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        invited_count: int | None | Unset
        if isinstance(self.invited_count, Unset):
            invited_count = UNSET
        else:
            invited_count = self.invited_count

        reward_points: float | None | Unset
        if isinstance(self.reward_points, Unset):
            reward_points = UNSET
        else:
            reward_points = self.reward_points

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if invited_count is not UNSET:
            field_dict["invitedCount"] = invited_count
        if reward_points is not UNSET:
            field_dict["rewardPoints"] = reward_points

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))

        def _parse_invited_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invited_count = _parse_invited_count(d.pop("invitedCount", UNSET))

        def _parse_reward_points(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        reward_points = _parse_reward_points(d.pop("rewardPoints", UNSET))

        real_fi_referrals = cls(
            code=code,
            created_at=created_at,
            invited_count=invited_count,
            reward_points=reward_points,
        )

        real_fi_referrals.additional_properties = d
        return real_fi_referrals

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
