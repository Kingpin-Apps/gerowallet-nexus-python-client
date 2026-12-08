from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dust_registration_utxo_dto import DustRegistrationUtxoDto


T = TypeVar("T", bound="DustRegistrationsResponse")


@_attrs_define
class DustRegistrationsResponse:
    """
    Attributes:
        registrations (list[DustRegistrationUtxoDto] | Unset):
    """

    registrations: list[DustRegistrationUtxoDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registrations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.registrations, Unset):
            registrations = []
            for registrations_item_data in self.registrations:
                registrations_item = registrations_item_data.to_dict()
                registrations.append(registrations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registrations is not UNSET:
            field_dict["registrations"] = registrations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dust_registration_utxo_dto import DustRegistrationUtxoDto

        d = dict(src_dict)
        _registrations = d.pop("registrations", UNSET)
        registrations: list[DustRegistrationUtxoDto] | Unset = UNSET
        if _registrations is not UNSET:
            registrations = []
            for registrations_item_data in _registrations:
                registrations_item = DustRegistrationUtxoDto.from_dict(registrations_item_data)

                registrations.append(registrations_item)

        dust_registrations_response = cls(
            registrations=registrations,
        )

        dust_registrations_response.additional_properties = d
        return dust_registrations_response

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
