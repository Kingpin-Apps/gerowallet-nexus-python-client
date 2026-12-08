from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuildNightDustRegistrationTxRequest")


@_attrs_define
class BuildNightDustRegistrationTxRequest:
    """
    Attributes:
        from_address (str):
        public_key_hex (str):
        address_hex (str):
        dust_receiver_address_bech32 (str):
        ttl_ms (int | None | Unset):
    """

    from_address: str
    public_key_hex: str
    address_hex: str
    dust_receiver_address_bech32: str
    ttl_ms: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_address = self.from_address

        public_key_hex = self.public_key_hex

        address_hex = self.address_hex

        dust_receiver_address_bech32 = self.dust_receiver_address_bech32

        ttl_ms: int | None | Unset
        if isinstance(self.ttl_ms, Unset):
            ttl_ms = UNSET
        else:
            ttl_ms = self.ttl_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from_address": from_address,
                "public_key_hex": public_key_hex,
                "address_hex": address_hex,
                "dust_receiver_address_bech32": dust_receiver_address_bech32,
            }
        )
        if ttl_ms is not UNSET:
            field_dict["ttl_ms"] = ttl_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_address = d.pop("from_address")

        public_key_hex = d.pop("public_key_hex")

        address_hex = d.pop("address_hex")

        dust_receiver_address_bech32 = d.pop("dust_receiver_address_bech32")

        def _parse_ttl_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttl_ms = _parse_ttl_ms(d.pop("ttl_ms", UNSET))

        build_night_dust_registration_tx_request = cls(
            from_address=from_address,
            public_key_hex=public_key_hex,
            address_hex=address_hex,
            dust_receiver_address_bech32=dust_receiver_address_bech32,
            ttl_ms=ttl_ms,
        )

        build_night_dust_registration_tx_request.additional_properties = d
        return build_night_dust_registration_tx_request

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
