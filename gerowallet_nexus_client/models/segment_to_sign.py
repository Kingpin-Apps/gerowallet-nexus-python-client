from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.segment_to_sign_role import SegmentToSignRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="SegmentToSign")


@_attrs_define
class SegmentToSign:
    """
    Attributes:
        index (int | Unset):
        role (SegmentToSignRole | Unset):
        data_hex (str | Unset):
    """

    index: int | Unset = UNSET
    role: SegmentToSignRole | Unset = UNSET
    data_hex: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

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
        index = d.pop("index", UNSET)

        _role = d.pop("role", UNSET)
        role: SegmentToSignRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = SegmentToSignRole(_role)

        data_hex = d.pop("dataHex", UNSET)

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
