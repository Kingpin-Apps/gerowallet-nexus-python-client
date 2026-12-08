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
        allowed_paths (list[str] | None | Unset): The Ant patterns the key may reach. Null for an unscoped key.
        surface_complete (bool | None | Unset): True when the stored allowlist is the current partner gateway surface.
            False means the key was issued before the surface last grew and missed the backfill, which refuses the widget's
            reads.
    """

    allowed_paths: list[str] | None | Unset = UNSET
    surface_complete: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_paths: list[str] | None | Unset
        if isinstance(self.allowed_paths, Unset):
            allowed_paths = UNSET
        elif isinstance(self.allowed_paths, list):
            allowed_paths = self.allowed_paths

        else:
            allowed_paths = self.allowed_paths

        surface_complete: bool | None | Unset
        if isinstance(self.surface_complete, Unset):
            surface_complete = UNSET
        else:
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

        def _parse_allowed_paths(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_paths_type_0 = cast(list[str], data)

                return allowed_paths_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_paths = _parse_allowed_paths(d.pop("allowedPaths", UNSET))

        def _parse_surface_complete(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        surface_complete = _parse_surface_complete(d.pop("surfaceComplete", UNSET))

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
