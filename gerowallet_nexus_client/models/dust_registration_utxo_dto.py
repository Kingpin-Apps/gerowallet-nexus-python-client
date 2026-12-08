from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DustRegistrationUtxoDto")


@_attrs_define
class DustRegistrationUtxoDto:
    """
    Attributes:
        tx_hash (None | str | Unset):
        output_index (int | None | Unset):
        dust_address_hex (None | str | Unset):
        lovelace (None | str | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    dust_address_hex: None | str | Unset = UNSET
    lovelace: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        output_index: int | None | Unset
        if isinstance(self.output_index, Unset):
            output_index = UNSET
        else:
            output_index = self.output_index

        dust_address_hex: None | str | Unset
        if isinstance(self.dust_address_hex, Unset):
            dust_address_hex = UNSET
        else:
            dust_address_hex = self.dust_address_hex

        lovelace: None | str | Unset
        if isinstance(self.lovelace, Unset):
            lovelace = UNSET
        else:
            lovelace = self.lovelace

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if output_index is not UNSET:
            field_dict["output_index"] = output_index
        if dust_address_hex is not UNSET:
            field_dict["dust_address_hex"] = dust_address_hex
        if lovelace is not UNSET:
            field_dict["lovelace"] = lovelace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("tx_hash", UNSET))

        def _parse_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_index = _parse_output_index(d.pop("output_index", UNSET))

        def _parse_dust_address_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dust_address_hex = _parse_dust_address_hex(d.pop("dust_address_hex", UNSET))

        def _parse_lovelace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lovelace = _parse_lovelace(d.pop("lovelace", UNSET))

        dust_registration_utxo_dto = cls(
            tx_hash=tx_hash,
            output_index=output_index,
            dust_address_hex=dust_address_hex,
            lovelace=lovelace,
        )

        dust_registration_utxo_dto.additional_properties = d
        return dust_registration_utxo_dto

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
