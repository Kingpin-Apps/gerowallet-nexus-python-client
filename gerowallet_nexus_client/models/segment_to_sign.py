from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.segment_to_sign_role import SegmentToSignRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="SegmentToSign")


@_attrs_define
class SegmentToSign:
    """
    Attributes:
        index (int | None | Unset):
        role (SegmentToSignRole | Unset):
        data_hex (None | str | Unset):
    """

    index: int | None | Unset = UNSET
    role: SegmentToSignRole | Unset = UNSET
    data_hex: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index: int | None | Unset
        if isinstance(self.index, Unset):
            index = UNSET
        else:
            index = self.index

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        data_hex: None | str | Unset
        if isinstance(self.data_hex, Unset):
            data_hex = UNSET
        else:
            data_hex = self.data_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if index is not UNSET:
            field_dict["index"] = index
        if role is not UNSET:
            field_dict["role"] = role
        if data_hex is not UNSET:
            field_dict["dataHex"] = data_hex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        index = _parse_index(d.pop("index", UNSET))

        _role = d.pop("role", UNSET)
        role: SegmentToSignRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = SegmentToSignRole(_role)

        def _parse_data_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_hex = _parse_data_hex(d.pop("dataHex", UNSET))

        segment_to_sign = cls(
            index=index,
            role=role,
            data_hex=data_hex,
        )

        segment_to_sign.additional_properties = d
        return segment_to_sign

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
