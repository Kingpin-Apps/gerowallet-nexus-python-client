from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerBrandingResponse")


@_attrs_define
class PartnerBrandingResponse:
    """Widget branding for a partner key.

    Attributes:
        logo_data_uri (str | Unset): Self-contained data URI the widget renders inline. Null when unset. Inline rather
            than a URL because the widget bundle is CSP-locked with no external image fetch, so a hosted URL would simply be
            blocked in a partner's page.
        logo_mime_type (str | Unset): Image type proven by the file's magic bytes, not the uploader's claim. Example:
            image/png.
        logo_bytes (int | Unset): Decoded image size in bytes. Example: 12480.
        updated_at (datetime.datetime | Unset): When the logo was last replaced.
    """

    logo_data_uri: str | Unset = UNSET
    logo_mime_type: str | Unset = UNSET
    logo_bytes: int | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        logo_data_uri = self.logo_data_uri

        logo_mime_type = self.logo_mime_type

        logo_bytes = self.logo_bytes

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if logo_data_uri is not UNSET:
            field_dict["logoDataUri"] = logo_data_uri
        if logo_mime_type is not UNSET:
            field_dict["logoMimeType"] = logo_mime_type
        if logo_bytes is not UNSET:
            field_dict["logoBytes"] = logo_bytes
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        logo_data_uri = d.pop("logoDataUri", UNSET)

        logo_mime_type = d.pop("logoMimeType", UNSET)

        logo_bytes = d.pop("logoBytes", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        partner_branding_response = cls(
            logo_data_uri=logo_data_uri,
            logo_mime_type=logo_mime_type,
            logo_bytes=logo_bytes,
            updated_at=updated_at,
        )

        partner_branding_response.additional_properties = d
        return partner_branding_response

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
