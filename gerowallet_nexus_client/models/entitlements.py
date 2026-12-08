from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Entitlements")


@_attrs_define
class Entitlements:
    """Add-on grants carried by the key itself.

    Attributes:
        transaction_builder (bool | None | Unset): The key's own transactionBuilder grant: true granted, false denied,
            null when the key inherits from the owner's subscription instead.
    """

    transaction_builder: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        transaction_builder: bool | None | Unset
        if isinstance(self.transaction_builder, Unset):
            transaction_builder = UNSET
        else:
            transaction_builder = self.transaction_builder

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if transaction_builder is not UNSET:
            field_dict["transactionBuilder"] = transaction_builder

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_transaction_builder(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        transaction_builder = _parse_transaction_builder(d.pop("transactionBuilder", UNSET))

        entitlements = cls(
            transaction_builder=transaction_builder,
        )

        entitlements.additional_properties = d
        return entitlements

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
