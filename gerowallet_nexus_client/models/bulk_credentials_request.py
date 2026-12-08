from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BulkCredentialsRequest")


@_attrs_define
class BulkCredentialsRequest:
    """Bulk payment-credential lookup request

    Attributes:
        credentials (list[str]): Payment credential hashes, 56 hex chars each, max 25 per call Example:
            ['87be75696aea59b41b36415d0b7c8b7a0c21fe3dd5a63939acfbc3a0'].
    """

    credentials: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credentials = self.credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentials": credentials,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credentials = cast(list[str], d.pop("credentials"))

        bulk_credentials_request = cls(
            credentials=credentials,
        )

        bulk_credentials_request.additional_properties = d
        return bulk_credentials_request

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
