from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        threshold_numerator (int | None | Unset):
        threshold_denominator (int | None | Unset):
        members (list[CommitteeMemberDto] | None | Unset):
    """

    threshold_numerator: int | None | Unset = UNSET
    threshold_denominator: int | None | Unset = UNSET
    members: list[CommitteeMemberDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        threshold_numerator: int | None | Unset
        if isinstance(self.threshold_numerator, Unset):
            threshold_numerator = UNSET
        else:
            threshold_numerator = self.threshold_numerator

        threshold_denominator: int | None | Unset
        if isinstance(self.threshold_denominator, Unset):
            threshold_denominator = UNSET
        else:
            threshold_denominator = self.threshold_denominator

        members: list[dict[str, Any]] | None | Unset
        if isinstance(self.members, Unset):
            members = UNSET
        elif isinstance(self.members, list):
            members = []
            for members_type_0_item_data in self.members:
                members_type_0_item = members_type_0_item_data.to_dict()
                members.append(members_type_0_item)

        else:
            members = self.members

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

        def _parse_threshold_numerator(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        threshold_numerator = _parse_threshold_numerator(d.pop("thresholdNumerator", UNSET))

        def _parse_threshold_denominator(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        threshold_denominator = _parse_threshold_denominator(d.pop("thresholdDenominator", UNSET))

        def _parse_members(data: object) -> list[CommitteeMemberDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                members_type_0 = []
                _members_type_0 = data
                for members_type_0_item_data in _members_type_0:
                    members_type_0_item = CommitteeMemberDto.from_dict(members_type_0_item_data)

                    members_type_0.append(members_type_0_item)

                return members_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CommitteeMemberDto] | None | Unset, data)

        members = _parse_members(d.pop("members", UNSET))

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
