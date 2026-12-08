from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddressInscriptionDto")


@_attrs_define
class AddressInscriptionDto:
    """Inscription held at an address, with its current UTXO location

    Attributes:
        id (str | Unset): Inscription ID (txidiN)
        number (int | Unset): Sequential inscription number
        satpoint (str | Unset): Current location, txid:vout:offset
        txid (str | Unset): Location txid (parsed from satpoint)
        vout (int | Unset): Location output index (parsed from satpoint)
        sat_offset (int | Unset): Sat offset within the output (parsed from satpoint)
        value (int | Unset): Satoshi value of the holding output
        genesis_height (int | Unset): Block height where the inscription was created
    """

    id: str | Unset = UNSET
    number: int | Unset = UNSET
    satpoint: str | Unset = UNSET
    txid: str | Unset = UNSET
    vout: int | Unset = UNSET
    sat_offset: int | Unset = UNSET
    value: int | Unset = UNSET
    genesis_height: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        number = self.number

        satpoint = self.satpoint

        txid = self.txid

        vout = self.vout

        sat_offset = self.sat_offset

        value = self.value

        genesis_height = self.genesis_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if number is not UNSET:
            field_dict["number"] = number
        if satpoint is not UNSET:
            field_dict["satpoint"] = satpoint
        if txid is not UNSET:
            field_dict["txid"] = txid
        if vout is not UNSET:
            field_dict["vout"] = vout
        if sat_offset is not UNSET:
            field_dict["satOffset"] = sat_offset
        if value is not UNSET:
            field_dict["value"] = value
        if genesis_height is not UNSET:
            field_dict["genesisHeight"] = genesis_height

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        number = d.pop("number", UNSET)

        satpoint = d.pop("satpoint", UNSET)

        txid = d.pop("txid", UNSET)

        vout = d.pop("vout", UNSET)

        sat_offset = d.pop("satOffset", UNSET)

        value = d.pop("value", UNSET)

        genesis_height = d.pop("genesisHeight", UNSET)

        address_inscription_dto = cls(
            id=id,
            number=number,
            satpoint=satpoint,
            txid=txid,
            vout=vout,
            sat_offset=sat_offset,
            value=value,
            genesis_height=genesis_height,
        )

        address_inscription_dto.additional_properties = d
        return address_inscription_dto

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
