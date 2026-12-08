from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerBrandingResponse")


@_attrs_define
class PartnerBrandingResponse:
    """Widget branding for a partner key.

    Attributes:
        logo_data_uri (None | str | Unset): Self-contained data URI the widget renders inline. Null when unset. Inline
            rather than a URL because the widget bundle is CSP-locked with no external image fetch, so a hosted URL would
            simply be blocked in a partner's page.
        logo_mime_type (None | str | Unset): Image type proven by the file's magic bytes, not the uploader's claim.
            Example: image/png.
        logo_bytes (int | None | Unset): Decoded image size in bytes. Example: 12480.
        updated_at (datetime.datetime | None | Unset): When the logo was last replaced.
    """

    logo_data_uri: None | str | Unset = UNSET
    logo_mime_type: None | str | Unset = UNSET
    logo_bytes: int | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        logo_data_uri: None | str | Unset
        if isinstance(self.logo_data_uri, Unset):
            logo_data_uri = UNSET
        else:
            logo_data_uri = self.logo_data_uri

        logo_mime_type: None | str | Unset
        if isinstance(self.logo_mime_type, Unset):
            logo_mime_type = UNSET
        else:
            logo_mime_type = self.logo_mime_type

        logo_bytes: int | None | Unset
        if isinstance(self.logo_bytes, Unset):
            logo_bytes = UNSET
        else:
            logo_bytes = self.logo_bytes

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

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

        def _parse_logo_data_uri(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_data_uri = _parse_logo_data_uri(d.pop("logoDataUri", UNSET))

        def _parse_logo_mime_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_mime_type = _parse_logo_mime_type(d.pop("logoMimeType", UNSET))

        def _parse_logo_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        logo_bytes = _parse_logo_bytes(d.pop("logoBytes", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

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
