from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InscriptionDto")


@_attrs_define
class InscriptionDto:
    """
    Attributes:
        id (str | Unset):
        number (int | Unset):
        address (str | Unset):
        content_type (str | Unset):
        content_length (int | Unset):
        fee (int | Unset):
        height (int | Unset):
        timestamp (int | Unset):
        value (int | Unset):
        sat (int | Unset):
        satpoint (str | Unset):
        parents (list[str] | Unset):
        children (list[str] | Unset):
        child_count (int | Unset):
        charms (list[str] | Unset):
        metaprotocol (str | Unset):
        rune (str | Unset):
        properties (Any | Unset):
    """

    id: str | Unset = UNSET
    number: int | Unset = UNSET
    address: str | Unset = UNSET
    content_type: str | Unset = UNSET
    content_length: int | Unset = UNSET
    fee: int | Unset = UNSET
    height: int | Unset = UNSET
    timestamp: int | Unset = UNSET
    value: int | Unset = UNSET
    sat: int | Unset = UNSET
    satpoint: str | Unset = UNSET
    parents: list[str] | Unset = UNSET
    children: list[str] | Unset = UNSET
    child_count: int | Unset = UNSET
    charms: list[str] | Unset = UNSET
    metaprotocol: str | Unset = UNSET
    rune: str | Unset = UNSET
    properties: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        number = self.number

        address = self.address

        content_type = self.content_type

        content_length = self.content_length

        fee = self.fee

        height = self.height

        timestamp = self.timestamp

        value = self.value

        sat = self.sat

        satpoint = self.satpoint

        parents: list[str] | Unset = UNSET
        if not isinstance(self.parents, Unset):
            parents = self.parents

        children: list[str] | Unset = UNSET
        if not isinstance(self.children, Unset):
            children = self.children

        child_count = self.child_count

        charms: list[str] | Unset = UNSET
        if not isinstance(self.charms, Unset):
            charms = self.charms

        metaprotocol = self.metaprotocol

        rune = self.rune

        properties = self.properties

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if number is not UNSET:
            field_dict["number"] = number
        if address is not UNSET:
            field_dict["address"] = address
        if content_type is not UNSET:
            field_dict["contentType"] = content_type
        if content_length is not UNSET:
            field_dict["contentLength"] = content_length
        if fee is not UNSET:
            field_dict["fee"] = fee
        if height is not UNSET:
            field_dict["height"] = height
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if value is not UNSET:
            field_dict["value"] = value
        if sat is not UNSET:
            field_dict["sat"] = sat
        if satpoint is not UNSET:
            field_dict["satpoint"] = satpoint
        if parents is not UNSET:
            field_dict["parents"] = parents
        if children is not UNSET:
            field_dict["children"] = children
        if child_count is not UNSET:
            field_dict["childCount"] = child_count
        if charms is not UNSET:
            field_dict["charms"] = charms
        if metaprotocol is not UNSET:
            field_dict["metaprotocol"] = metaprotocol
        if rune is not UNSET:
            field_dict["rune"] = rune
        if properties is not UNSET:
            field_dict["properties"] = properties

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        number = d.pop("number", UNSET)

        address = d.pop("address", UNSET)

        content_type = d.pop("contentType", UNSET)

        content_length = d.pop("contentLength", UNSET)

        fee = d.pop("fee", UNSET)

        height = d.pop("height", UNSET)

        timestamp = d.pop("timestamp", UNSET)

        value = d.pop("value", UNSET)

        sat = d.pop("sat", UNSET)

        satpoint = d.pop("satpoint", UNSET)

        parents = cast(list[str], d.pop("parents", UNSET))

        children = cast(list[str], d.pop("children", UNSET))

        child_count = d.pop("childCount", UNSET)

        charms = cast(list[str], d.pop("charms", UNSET))

        metaprotocol = d.pop("metaprotocol", UNSET)

        rune = d.pop("rune", UNSET)

        properties = d.pop("properties", UNSET)

        inscription_dto = cls(
            id=id,
            number=number,
            address=address,
            content_type=content_type,
            content_length=content_length,
            fee=fee,
            height=height,
            timestamp=timestamp,
            value=value,
            sat=sat,
            satpoint=satpoint,
            parents=parents,
            children=children,
            child_count=child_count,
            charms=charms,
            metaprotocol=metaprotocol,
            rune=rune,
            properties=properties,
        )

        inscription_dto.additional_properties = d
        return inscription_dto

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
