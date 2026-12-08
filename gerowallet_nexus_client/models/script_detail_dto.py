from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ScriptDetailDto")


@_attrs_define
class ScriptDetailDto:
    """
    Attributes:
        hash_ (str | Unset):
        type_ (str | Unset):
        cbor (str | Unset):
        size (int | Unset):
        json (Any | Unset):
    """

    hash_: str | Unset = UNSET
    type_: str | Unset = UNSET
    cbor: str | Unset = UNSET
    size: int | Unset = UNSET
    json: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        type_ = self.type_

        cbor = self.cbor

        size = self.size

        json = self.json

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if type_ is not UNSET:
            field_dict["type"] = type_
        if cbor is not UNSET:
            field_dict["cbor"] = cbor
        if size is not UNSET:
            field_dict["size"] = size
        if json is not UNSET:
            field_dict["json"] = json

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        type_ = d.pop("type", UNSET)

        cbor = d.pop("cbor", UNSET)

        size = d.pop("size", UNSET)

        json = d.pop("json", UNSET)

        script_detail_dto = cls(
            hash_=hash_,
            type_=type_,
            cbor=cbor,
            size=size,
            json=json,
        )

        script_detail_dto.additional_properties = d
        return script_detail_dto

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
