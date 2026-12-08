from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuildDustRegistrationTxRequest")


@_attrs_define
class BuildDustRegistrationTxRequest:
    """
    Attributes:
        cardano_address (str):
        dust_address_hex (str):
        payment_key_hash_hex (None | str | Unset):
    """

    cardano_address: str
    dust_address_hex: str
    payment_key_hash_hex: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cardano_address = self.cardano_address

        dust_address_hex = self.dust_address_hex

        payment_key_hash_hex: None | str | Unset
        if isinstance(self.payment_key_hash_hex, Unset):
            payment_key_hash_hex = UNSET
        else:
            payment_key_hash_hex = self.payment_key_hash_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cardano_address": cardano_address,
                "dust_address_hex": dust_address_hex,
            }
        )
        if payment_key_hash_hex is not UNSET:
            field_dict["payment_key_hash_hex"] = payment_key_hash_hex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cardano_address = d.pop("cardano_address")

        dust_address_hex = d.pop("dust_address_hex")

        def _parse_payment_key_hash_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_key_hash_hex = _parse_payment_key_hash_hex(d.pop("payment_key_hash_hex", UNSET))

        build_dust_registration_tx_request = cls(
            cardano_address=cardano_address,
            dust_address_hex=dust_address_hex,
            payment_key_hash_hex=payment_key_hash_hex,
        )

        build_dust_registration_tx_request.additional_properties = d
        return build_dust_registration_tx_request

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
