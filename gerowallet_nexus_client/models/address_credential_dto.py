from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.address_credential_dto_kind import AddressCredentialDtoKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="AddressCredentialDto")


@_attrs_define
class AddressCredentialDto:
    """A Cardano address credential (key hash or script hash)

    Attributes:
        kind (AddressCredentialDtoKind | Unset): Credential kind Example: key.
        hash_ (str | Unset): Hex-encoded 28-byte credential hash Example:
            9493315cd92eb5d8c4304e67b7e16ae36d61d34502694657811a2c8e.
    """

    kind: AddressCredentialDtoKind | Unset = UNSET
    hash_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        hash_ = self.hash_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if hash_ is not UNSET:
            field_dict["hash"] = hash_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: AddressCredentialDtoKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = AddressCredentialDtoKind(_kind)

        hash_ = d.pop("hash", UNSET)

        address_credential_dto = cls(
            kind=kind,
            hash_=hash_,
        )

        address_credential_dto.additional_properties = d
        return address_credential_dto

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
