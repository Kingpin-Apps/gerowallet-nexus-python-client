from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SubmitNightDustRegistrationTxRequest")


@_attrs_define
class SubmitNightDustRegistrationTxRequest:
    """
    Attributes:
        unproven_tx_hex (str):
        signature_hex (str):
    """

    unproven_tx_hex: str
    signature_hex: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unproven_tx_hex = self.unproven_tx_hex

        signature_hex = self.signature_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unproven_tx_hex": unproven_tx_hex,
                "signature_hex": signature_hex,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unproven_tx_hex = d.pop("unproven_tx_hex")

        signature_hex = d.pop("signature_hex")

        submit_night_dust_registration_tx_request = cls(
            unproven_tx_hex=unproven_tx_hex,
            signature_hex=signature_hex,
        )

        submit_night_dust_registration_tx_request.additional_properties = d
        return submit_night_dust_registration_tx_request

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
