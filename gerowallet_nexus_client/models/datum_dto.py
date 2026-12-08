from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatumDto")


@_attrs_define
class DatumDto:
    """
    Attributes:
        hash_ (str | Unset):
        cbor (str | Unset):
        json (Any | Unset):
    """

    hash_: str | Unset = UNSET
    cbor: str | Unset = UNSET
    json: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        cbor = self.cbor

        json = self.json

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if cbor is not UNSET:
            field_dict["cbor"] = cbor
        if json is not UNSET:
            field_dict["json"] = json

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        cbor = d.pop("cbor", UNSET)

        json = d.pop("json", UNSET)

        datum_dto = cls(
            hash_=hash_,
            cbor=cbor,
            json=json,
        )

        datum_dto.additional_properties = d
        return datum_dto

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
