from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiReferrals")


@_attrs_define
class RealFiReferrals:
    """A wallet's referral code and what it has earned

    Attributes:
        code (str | Unset): The wallet's own referral code; null until one is issued
        created_at (str | Unset): When the code was issued
        invited_count (int | Unset): Number of wallets invited Example: 14.
        reward_points (float | Unset): Points earned from referees Example: 8400.
    """

    code: str | Unset = UNSET
    created_at: str | Unset = UNSET
    invited_count: int | Unset = UNSET
    reward_points: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        created_at = self.created_at

        invited_count = self.invited_count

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
        code = d.pop("code", UNSET)

        created_at = d.pop("createdAt", UNSET)

        invited_count = d.pop("invitedCount", UNSET)

        reward_points = d.pop("rewardPoints", UNSET)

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
