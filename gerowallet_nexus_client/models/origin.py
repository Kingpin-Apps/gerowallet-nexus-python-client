from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Origin")


@_attrs_define
class Origin:
    """The request's Origin, and the key's registered origins.

    Attributes:
        presented (None | str | Unset): The Origin header on this request. Absent when none was sent, and always absent
            on the dashboard endpoint. Example: https://app.partner.com.
        registered (bool | None | Unset): Whether the presented Origin is registered on this key. Null when there was no
            Origin to check.
        registered_count (int | None | Unset): How many origins are registered on the key. The list itself is never
            returned to a caller who only holds the key. Example: 2.
        allowed_origins (list[str] | None | Unset): The registered origins. Returned only to the key's owner over a
            browser session, never to a caller presenting the key.
    """

    presented: None | str | Unset = UNSET
    registered: bool | None | Unset = UNSET
    registered_count: int | None | Unset = UNSET
    allowed_origins: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        presented: None | str | Unset
        if isinstance(self.presented, Unset):
            presented = UNSET
        else:
            presented = self.presented

        registered: bool | None | Unset
        if isinstance(self.registered, Unset):
            registered = UNSET
        else:
            registered = self.registered

        registered_count: int | None | Unset
        if isinstance(self.registered_count, Unset):
            registered_count = UNSET
        else:
            registered_count = self.registered_count

        allowed_origins: list[str] | None | Unset
        if isinstance(self.allowed_origins, Unset):
            allowed_origins = UNSET
        elif isinstance(self.allowed_origins, list):
            allowed_origins = self.allowed_origins

        else:
            allowed_origins = self.allowed_origins

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if presented is not UNSET:
            field_dict["presented"] = presented
        if registered is not UNSET:
            field_dict["registered"] = registered
        if registered_count is not UNSET:
            field_dict["registeredCount"] = registered_count
        if allowed_origins is not UNSET:
            field_dict["allowedOrigins"] = allowed_origins

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_presented(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        presented = _parse_presented(d.pop("presented", UNSET))

        def _parse_registered(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        registered = _parse_registered(d.pop("registered", UNSET))

        def _parse_registered_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        registered_count = _parse_registered_count(d.pop("registeredCount", UNSET))

        def _parse_allowed_origins(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_origins_type_0 = cast(list[str], data)

                return allowed_origins_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_origins = _parse_allowed_origins(d.pop("allowedOrigins", UNSET))

        origin = cls(
            presented=presented,
            registered=registered,
            registered_count=registered_count,
            allowed_origins=allowed_origins,
        )

        origin.additional_properties = d
        return origin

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
