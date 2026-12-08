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
        hash_ (None | str | Unset):
        cred_type (None | str | Unset):
        start_epoch (int | None | Unset):
        expired_epoch (int | None | Unset):
        hot_hashes (list[str] | None | Unset):
    """

    hash_: None | str | Unset = UNSET
    cred_type: None | str | Unset = UNSET
    start_epoch: int | None | Unset = UNSET
    expired_epoch: int | None | Unset = UNSET
    hot_hashes: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        cred_type: None | str | Unset
        if isinstance(self.cred_type, Unset):
            cred_type = UNSET
        else:
            cred_type = self.cred_type

        start_epoch: int | None | Unset
        if isinstance(self.start_epoch, Unset):
            start_epoch = UNSET
        else:
            start_epoch = self.start_epoch

        expired_epoch: int | None | Unset
        if isinstance(self.expired_epoch, Unset):
            expired_epoch = UNSET
        else:
            expired_epoch = self.expired_epoch

        hot_hashes: list[str] | None | Unset
        if isinstance(self.hot_hashes, Unset):
            hot_hashes = UNSET
        elif isinstance(self.hot_hashes, list):
            hot_hashes = self.hot_hashes

        else:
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

        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))

        def _parse_cred_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cred_type = _parse_cred_type(d.pop("credType", UNSET))

        def _parse_start_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        start_epoch = _parse_start_epoch(d.pop("startEpoch", UNSET))

        def _parse_expired_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expired_epoch = _parse_expired_epoch(d.pop("expiredEpoch", UNSET))

        def _parse_hot_hashes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                hot_hashes_type_0 = cast(list[str], data)

                return hot_hashes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        hot_hashes = _parse_hot_hashes(d.pop("hotHashes", UNSET))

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
