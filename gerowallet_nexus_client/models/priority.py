from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Priority")


@_attrs_define
class Priority:
    """
    Attributes:
        normal (str | Unset):
        fast (str | Unset):
    """

    normal: str | Unset = UNSET
    fast: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        normal = self.normal

        fast = self.fast

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if normal is not UNSET:
            field_dict["normal"] = normal
        if fast is not UNSET:
            field_dict["fast"] = fast

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        normal = d.pop("normal", UNSET)

        fast = d.pop("fast", UNSET)

        priority = cls(
            normal=normal,
            fast=fast,
        )

        priority.additional_properties = d
        return priority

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
