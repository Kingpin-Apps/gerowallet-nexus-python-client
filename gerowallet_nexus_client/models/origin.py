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
        presented (str | Unset): The Origin header on this request. Absent when none was sent, and always absent on the
            dashboard endpoint. Example: https://app.partner.com.
        registered (bool | Unset): Whether the presented Origin is registered on this key. Null when there was no Origin
            to check.
        registered_count (int | Unset): How many origins are registered on the key. The list itself is never returned to
            a caller who only holds the key. Example: 2.
        allowed_origins (list[str] | Unset): The registered origins. Returned only to the key's owner over a browser
            session, never to a caller presenting the key.
    """

    presented: str | Unset = UNSET
    registered: bool | Unset = UNSET
    registered_count: int | Unset = UNSET
    allowed_origins: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        presented = self.presented

        registered = self.registered

        registered_count = self.registered_count

        allowed_origins: list[str] | Unset = UNSET
        if not isinstance(self.allowed_origins, Unset):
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
        presented = d.pop("presented", UNSET)

        registered = d.pop("registered", UNSET)

        registered_count = d.pop("registeredCount", UNSET)

        allowed_origins = cast(list[str], d.pop("allowedOrigins", UNSET))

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
