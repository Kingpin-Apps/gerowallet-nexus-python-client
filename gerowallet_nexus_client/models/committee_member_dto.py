from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommitteeMemberDto")


@_attrs_define
class CommitteeMemberDto:
    """
    Attributes:
        hash_ (str | Unset):
        cred_type (str | Unset):
        start_epoch (int | Unset):
        expired_epoch (int | Unset):
        hot_hashes (list[str] | Unset):
    """

    hash_: str | Unset = UNSET
    cred_type: str | Unset = UNSET
    start_epoch: int | Unset = UNSET
    expired_epoch: int | Unset = UNSET
    hot_hashes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        cred_type = self.cred_type

        start_epoch = self.start_epoch

        expired_epoch = self.expired_epoch

        hot_hashes: list[str] | Unset = UNSET
        if not isinstance(self.hot_hashes, Unset):
            hot_hashes = self.hot_hashes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if cred_type is not UNSET:
            field_dict["credType"] = cred_type
        if start_epoch is not UNSET:
            field_dict["startEpoch"] = start_epoch
        if expired_epoch is not UNSET:
            field_dict["expiredEpoch"] = expired_epoch
        if hot_hashes is not UNSET:
            field_dict["hotHashes"] = hot_hashes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        cred_type = d.pop("credType", UNSET)

        start_epoch = d.pop("startEpoch", UNSET)

        expired_epoch = d.pop("expiredEpoch", UNSET)

        hot_hashes = cast(list[str], d.pop("hotHashes", UNSET))

        committee_member_dto = cls(
            hash_=hash_,
            cred_type=cred_type,
            start_epoch=start_epoch,
            expired_epoch=expired_epoch,
            hot_hashes=hot_hashes,
        )

        committee_member_dto.additional_properties = d
        return committee_member_dto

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
