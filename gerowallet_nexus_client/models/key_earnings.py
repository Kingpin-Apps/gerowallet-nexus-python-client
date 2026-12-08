from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="KeyEarnings")


@_attrs_define
class KeyEarnings:
    """Earnings attributable to a single partner key.

    Attributes:
        key_id (UUID | Unset): API key id.
        key_name (str | Unset): Friendly key name, as shown in the dashboard. Example: songmarketcap-site.
        lifetime_lovelace (int | Unset): Everything ever accrued on this key, in lovelace. Example: 1250000000.
        paid_lovelace (int | Unset): Already paid out for this key, in lovelace. Example: 1000000000.
        unpaid_lovelace (int | Unset): Accrued but not yet paid for this key, in lovelace. Example: 250000000.
    """

    key_id: UUID | Unset = UNSET
    key_name: str | Unset = UNSET
    lifetime_lovelace: int | Unset = UNSET
    paid_lovelace: int | Unset = UNSET
    unpaid_lovelace: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key_id: str | Unset = UNSET
        if not isinstance(self.key_id, Unset):
            key_id = str(self.key_id)

        key_name = self.key_name

        lifetime_lovelace = self.lifetime_lovelace

        paid_lovelace = self.paid_lovelace

        unpaid_lovelace = self.unpaid_lovelace

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key_id is not UNSET:
            field_dict["keyId"] = key_id
        if key_name is not UNSET:
            field_dict["keyName"] = key_name
        if lifetime_lovelace is not UNSET:
            field_dict["lifetimeLovelace"] = lifetime_lovelace
        if paid_lovelace is not UNSET:
            field_dict["paidLovelace"] = paid_lovelace
        if unpaid_lovelace is not UNSET:
            field_dict["unpaidLovelace"] = unpaid_lovelace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _key_id = d.pop("keyId", UNSET)
        key_id: UUID | Unset
        if isinstance(_key_id, Unset):
            key_id = UNSET
        else:
            key_id = UUID(_key_id)

        key_name = d.pop("keyName", UNSET)

        lifetime_lovelace = d.pop("lifetimeLovelace", UNSET)

        paid_lovelace = d.pop("paidLovelace", UNSET)

        unpaid_lovelace = d.pop("unpaidLovelace", UNSET)

        key_earnings = cls(
            key_id=key_id,
            key_name=key_name,
            lifetime_lovelace=lifetime_lovelace,
            paid_lovelace=paid_lovelace,
            unpaid_lovelace=unpaid_lovelace,
        )

        key_earnings.additional_properties = d
        return key_earnings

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
