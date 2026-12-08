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
        id (None | str | Unset):
        number (int | None | Unset):
        address (None | str | Unset):
        content_type (None | str | Unset):
        content_length (int | None | Unset):
        fee (int | None | Unset):
        height (int | None | Unset):
        timestamp (int | None | Unset):
        value (int | None | Unset):
        sat (int | None | Unset):
        satpoint (None | str | Unset):
        parents (list[str] | None | Unset):
        children (list[str] | None | Unset):
        child_count (int | None | Unset):
        charms (list[str] | None | Unset):
        metaprotocol (None | str | Unset):
        rune (None | str | Unset):
        properties (Any | Unset):
    """

    id: None | str | Unset = UNSET
    number: int | None | Unset = UNSET
    address: None | str | Unset = UNSET
    content_type: None | str | Unset = UNSET
    content_length: int | None | Unset = UNSET
    fee: int | None | Unset = UNSET
    height: int | None | Unset = UNSET
    timestamp: int | None | Unset = UNSET
    value: int | None | Unset = UNSET
    sat: int | None | Unset = UNSET
    satpoint: None | str | Unset = UNSET
    parents: list[str] | None | Unset = UNSET
    children: list[str] | None | Unset = UNSET
    child_count: int | None | Unset = UNSET
    charms: list[str] | None | Unset = UNSET
    metaprotocol: None | str | Unset = UNSET
    rune: None | str | Unset = UNSET
    properties: Any | Unset = UNSET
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

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        content_type: None | str | Unset
        if isinstance(self.content_type, Unset):
            content_type = UNSET
        else:
            content_type = self.content_type

        content_length: int | None | Unset
        if isinstance(self.content_length, Unset):
            content_length = UNSET
        else:
            content_length = self.content_length

        fee: int | None | Unset
        if isinstance(self.fee, Unset):
            fee = UNSET
        else:
            fee = self.fee

        height: int | None | Unset
        if isinstance(self.height, Unset):
            height = UNSET
        else:
            height = self.height

        timestamp: int | None | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = self.timestamp

        value: int | None | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        sat: int | None | Unset
        if isinstance(self.sat, Unset):
            sat = UNSET
        else:
            sat = self.sat

        satpoint: None | str | Unset
        if isinstance(self.satpoint, Unset):
            satpoint = UNSET
        else:
            satpoint = self.satpoint

        parents: list[str] | None | Unset
        if isinstance(self.parents, Unset):
            parents = UNSET
        elif isinstance(self.parents, list):
            parents = self.parents

        else:
            parents = self.parents

        children: list[str] | None | Unset
        if isinstance(self.children, Unset):
            children = UNSET
        elif isinstance(self.children, list):
            children = self.children

        else:
            children = self.children

        child_count: int | None | Unset
        if isinstance(self.child_count, Unset):
            child_count = UNSET
        else:
            child_count = self.child_count

        charms: list[str] | None | Unset
        if isinstance(self.charms, Unset):
            charms = UNSET
        elif isinstance(self.charms, list):
            charms = self.charms

        else:
            charms = self.charms

        metaprotocol: None | str | Unset
        if isinstance(self.metaprotocol, Unset):
            metaprotocol = UNSET
        else:
            metaprotocol = self.metaprotocol

        rune: None | str | Unset
        if isinstance(self.rune, Unset):
            rune = UNSET
        else:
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

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_content_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_type = _parse_content_type(d.pop("contentType", UNSET))

        def _parse_content_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        content_length = _parse_content_length(d.pop("contentLength", UNSET))

        def _parse_fee(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fee = _parse_fee(d.pop("fee", UNSET))

        def _parse_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        height = _parse_height(d.pop("height", UNSET))

        def _parse_timestamp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_value(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_sat(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sat = _parse_sat(d.pop("sat", UNSET))

        def _parse_satpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        satpoint = _parse_satpoint(d.pop("satpoint", UNSET))

        def _parse_parents(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parents_type_0 = cast(list[str], data)

                return parents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        parents = _parse_parents(d.pop("parents", UNSET))

        def _parse_children(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                children_type_0 = cast(list[str], data)

                return children_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        children = _parse_children(d.pop("children", UNSET))

        def _parse_child_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        child_count = _parse_child_count(d.pop("childCount", UNSET))

        def _parse_charms(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                charms_type_0 = cast(list[str], data)

                return charms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        charms = _parse_charms(d.pop("charms", UNSET))

        def _parse_metaprotocol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metaprotocol = _parse_metaprotocol(d.pop("metaprotocol", UNSET))

        def _parse_rune(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rune = _parse_rune(d.pop("rune", UNSET))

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
