from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        registrations (list[DustRegistrationUtxoDto] | None | Unset):
    """

    registrations: list[DustRegistrationUtxoDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registrations: list[dict[str, Any]] | None | Unset
        if isinstance(self.registrations, Unset):
            registrations = UNSET
        elif isinstance(self.registrations, list):
            registrations = []
            for registrations_type_0_item_data in self.registrations:
                registrations_type_0_item = registrations_type_0_item_data.to_dict()
                registrations.append(registrations_type_0_item)

        else:
            registrations = self.registrations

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

        def _parse_registrations(data: object) -> list[DustRegistrationUtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                registrations_type_0 = []
                _registrations_type_0 = data
                for registrations_type_0_item_data in _registrations_type_0:
                    registrations_type_0_item = DustRegistrationUtxoDto.from_dict(registrations_type_0_item_data)

                    registrations_type_0.append(registrations_type_0_item)

                return registrations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DustRegistrationUtxoDto] | None | Unset, data)

        registrations = _parse_registrations(d.pop("registrations", UNSET))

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
