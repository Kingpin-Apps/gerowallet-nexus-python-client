from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.committee_member_dto import CommitteeMemberDto


T = TypeVar("T", bound="CommitteeDto")


@_attrs_define
class CommitteeDto:
    """
    Attributes:
        threshold_numerator (int | Unset):
        threshold_denominator (int | Unset):
        members (list[CommitteeMemberDto] | Unset):
    """

    threshold_numerator: int | Unset = UNSET
    threshold_denominator: int | Unset = UNSET
    members: list[CommitteeMemberDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        threshold_numerator = self.threshold_numerator

        threshold_denominator = self.threshold_denominator

        members: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.members, Unset):
            members = []
            for members_item_data in self.members:
                members_item = members_item_data.to_dict()
                members.append(members_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if threshold_numerator is not UNSET:
            field_dict["thresholdNumerator"] = threshold_numerator
        if threshold_denominator is not UNSET:
            field_dict["thresholdDenominator"] = threshold_denominator
        if members is not UNSET:
            field_dict["members"] = members

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.committee_member_dto import CommitteeMemberDto

        d = dict(src_dict)
        threshold_numerator = d.pop("thresholdNumerator", UNSET)

        threshold_denominator = d.pop("thresholdDenominator", UNSET)

        _members = d.pop("members", UNSET)
        members: list[CommitteeMemberDto] | Unset = UNSET
        if _members is not UNSET:
            members = []
            for members_item_data in _members:
                members_item = CommitteeMemberDto.from_dict(members_item_data)

                members.append(members_item)

        committee_dto = cls(
            threshold_numerator=threshold_numerator,
            threshold_denominator=threshold_denominator,
            members=members,
        )

        committee_dto.additional_properties = d
        return committee_dto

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
