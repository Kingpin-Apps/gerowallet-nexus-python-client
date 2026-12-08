from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuildNightDustRegistrationTxResponse")


@_attrs_define
class BuildNightDustRegistrationTxResponse:
    """
    Attributes:
        unproven_tx_hex (None | str | Unset):
        tx_hash (None | str | Unset):
        signature_payload_hex (None | str | Unset):
    """

    unproven_tx_hex: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    signature_payload_hex: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unproven_tx_hex: None | str | Unset
        if isinstance(self.unproven_tx_hex, Unset):
            unproven_tx_hex = UNSET
        else:
            unproven_tx_hex = self.unproven_tx_hex

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        signature_payload_hex: None | str | Unset
        if isinstance(self.signature_payload_hex, Unset):
            signature_payload_hex = UNSET
        else:
            signature_payload_hex = self.signature_payload_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unproven_tx_hex is not UNSET:
            field_dict["unproven_tx_hex"] = unproven_tx_hex
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if signature_payload_hex is not UNSET:
            field_dict["signature_payload_hex"] = signature_payload_hex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_unproven_tx_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unproven_tx_hex = _parse_unproven_tx_hex(d.pop("unproven_tx_hex", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("tx_hash", UNSET))

        def _parse_signature_payload_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signature_payload_hex = _parse_signature_payload_hex(d.pop("signature_payload_hex", UNSET))

        build_night_dust_registration_tx_response = cls(
            unproven_tx_hex=unproven_tx_hex,
            tx_hash=tx_hash,
            signature_payload_hex=signature_payload_hex,
        )

        build_night_dust_registration_tx_response.additional_properties = d
        return build_night_dust_registration_tx_response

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
