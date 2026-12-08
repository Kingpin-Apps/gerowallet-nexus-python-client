from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuildDustManageTxRequest")


@_attrs_define
class BuildDustManageTxRequest:
    """
    Attributes:
        cardano_address (str):
        registration_utxo_tx_hash (str):
        registration_utxo_output_index (int):
        payment_key_hash_hex (None | str | Unset):
        dust_address_hex (None | str | Unset):
    """

    cardano_address: str
    registration_utxo_tx_hash: str
    registration_utxo_output_index: int
    payment_key_hash_hex: None | str | Unset = UNSET
    dust_address_hex: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cardano_address = self.cardano_address

        registration_utxo_tx_hash = self.registration_utxo_tx_hash

        registration_utxo_output_index = self.registration_utxo_output_index

        payment_key_hash_hex: None | str | Unset
        if isinstance(self.payment_key_hash_hex, Unset):
            payment_key_hash_hex = UNSET
        else:
            payment_key_hash_hex = self.payment_key_hash_hex

        dust_address_hex: None | str | Unset
        if isinstance(self.dust_address_hex, Unset):
            dust_address_hex = UNSET
        else:
            dust_address_hex = self.dust_address_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cardano_address": cardano_address,
                "registration_utxo_tx_hash": registration_utxo_tx_hash,
                "registration_utxo_output_index": registration_utxo_output_index,
            }
        )
        if payment_key_hash_hex is not UNSET:
            field_dict["payment_key_hash_hex"] = payment_key_hash_hex
        if dust_address_hex is not UNSET:
            field_dict["dust_address_hex"] = dust_address_hex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cardano_address = d.pop("cardano_address")

        registration_utxo_tx_hash = d.pop("registration_utxo_tx_hash")

        registration_utxo_output_index = d.pop("registration_utxo_output_index")

        def _parse_payment_key_hash_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_key_hash_hex = _parse_payment_key_hash_hex(d.pop("payment_key_hash_hex", UNSET))

        def _parse_dust_address_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dust_address_hex = _parse_dust_address_hex(d.pop("dust_address_hex", UNSET))

        build_dust_manage_tx_request = cls(
            cardano_address=cardano_address,
            registration_utxo_tx_hash=registration_utxo_tx_hash,
            registration_utxo_output_index=registration_utxo_output_index,
            payment_key_hash_hex=payment_key_hash_hex,
            dust_address_hex=dust_address_hex,
        )

        build_dust_manage_tx_request.additional_properties = d
        return build_dust_manage_tx_request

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
