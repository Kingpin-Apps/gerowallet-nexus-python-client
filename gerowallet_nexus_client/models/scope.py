from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Scope")


@_attrs_define
class Scope:
    """The endpoint allowlist stored on the key.

    Attributes:
        allowed_paths (list[str] | Unset): The Ant patterns the key may reach. Null for an unscoped key.
        surface_complete (bool | Unset): True when the stored allowlist is the current partner gateway surface. False
            means the key was issued before the surface last grew and missed the backfill, which refuses the widget's reads.
    """

    allowed_paths: list[str] | Unset = UNSET
    surface_complete: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_paths: list[str] | Unset = UNSET
        if not isinstance(self.allowed_paths, Unset):
            allowed_paths = self.allowed_paths

        surface_complete = self.surface_complete

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed_paths is not UNSET:
            field_dict["allowedPaths"] = allowed_paths
        if surface_complete is not UNSET:
            field_dict["surfaceComplete"] = surface_complete

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed_paths = cast(list[str], d.pop("allowedPaths", UNSET))

        surface_complete = d.pop("surfaceComplete", UNSET)

        scope = cls(
            allowed_paths=allowed_paths,
            surface_complete=surface_complete,
        )

        scope.additional_properties = d
        return scope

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
