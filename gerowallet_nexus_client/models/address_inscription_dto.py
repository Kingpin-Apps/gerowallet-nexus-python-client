from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddressInscriptionDto")


@_attrs_define
class AddressInscriptionDto:
    """Inscription held at an address, with its current UTXO location

    Attributes:
        id (None | str | Unset): Inscription ID (txidiN)
        number (int | None | Unset): Sequential inscription number
        satpoint (None | str | Unset): Current location, txid:vout:offset
        txid (None | str | Unset): Location txid (parsed from satpoint)
        vout (int | None | Unset): Location output index (parsed from satpoint)
        sat_offset (int | None | Unset): Sat offset within the output (parsed from satpoint)
        value (int | None | Unset): Satoshi value of the holding output
        genesis_height (int | None | Unset): Block height where the inscription was created
    """

    id: None | str | Unset = UNSET
    number: int | None | Unset = UNSET
    satpoint: None | str | Unset = UNSET
    txid: None | str | Unset = UNSET
    vout: int | None | Unset = UNSET
    sat_offset: int | None | Unset = UNSET
    value: int | None | Unset = UNSET
    genesis_height: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        number: int | None | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        satpoint: None | str | Unset
        if isinstance(self.satpoint, Unset):
            satpoint = UNSET
        else:
            satpoint = self.satpoint

        txid: None | str | Unset
        if isinstance(self.txid, Unset):
            txid = UNSET
        else:
            txid = self.txid

        vout: int | None | Unset
        if isinstance(self.vout, Unset):
            vout = UNSET
        else:
            vout = self.vout

        sat_offset: int | None | Unset
        if isinstance(self.sat_offset, Unset):
            sat_offset = UNSET
        else:
            sat_offset = self.sat_offset

        value: int | None | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        genesis_height: int | None | Unset
        if isinstance(self.genesis_height, Unset):
            genesis_height = UNSET
        else:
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

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_satpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        satpoint = _parse_satpoint(d.pop("satpoint", UNSET))

        def _parse_txid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        txid = _parse_txid(d.pop("txid", UNSET))

        def _parse_vout(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        vout = _parse_vout(d.pop("vout", UNSET))

        def _parse_sat_offset(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sat_offset = _parse_sat_offset(d.pop("satOffset", UNSET))

        def _parse_value(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_genesis_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        genesis_height = _parse_genesis_height(d.pop("genesisHeight", UNSET))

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
