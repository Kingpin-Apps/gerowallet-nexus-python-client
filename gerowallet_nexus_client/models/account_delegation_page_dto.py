from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_delegation_dto import AccountDelegationDto


T = TypeVar("T", bound="AccountDelegationPageDto")


@_attrs_define
class AccountDelegationPageDto:
    """Paged delegation-certificate history

    Attributes:
        data (list[AccountDelegationDto] | Unset): Delegation certificates, newest first
        next_cursor (str | Unset): Opaque cursor for the next page; absent when the history is exhausted
    """

    data: list[AccountDelegationDto] | Unset = UNSET
    next_cursor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_delegation_dto import AccountDelegationDto

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[AccountDelegationDto] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = AccountDelegationDto.from_dict(data_item_data)

                data.append(data_item)

        next_cursor = d.pop("nextCursor", UNSET)

        account_delegation_page_dto = cls(
            data=data,
            next_cursor=next_cursor,
        )

        account_delegation_page_dto.additional_properties = d
        return account_delegation_page_dto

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
