from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MidnightMinClientVersion")


@_attrs_define
class MidnightMinClientVersion:
    """The oldest wallet build per platform that may write; null fields mean no minimum

    Attributes:
        extension (None | str | Unset): Extension version name Example: 3.2.0.
        ios (int | None | Unset): iOS build number (CFBundleVersion), not a version name: every iOS build reports the
            version name 1.0.0 Example: 412.
        android (int | None | Unset): Android build number (versionCode), not a version name Example: 149.
    """

    extension: None | str | Unset = UNSET
    ios: int | None | Unset = UNSET
    android: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        extension: None | str | Unset
        if isinstance(self.extension, Unset):
            extension = UNSET
        else:
            extension = self.extension

        ios: int | None | Unset
        if isinstance(self.ios, Unset):
            ios = UNSET
        else:
            ios = self.ios

        android: int | None | Unset
        if isinstance(self.android, Unset):
            android = UNSET
        else:
            android = self.android

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if extension is not UNSET:
            field_dict["extension"] = extension
        if ios is not UNSET:
            field_dict["ios"] = ios
        if android is not UNSET:
            field_dict["android"] = android

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_extension(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        extension = _parse_extension(d.pop("extension", UNSET))

        def _parse_ios(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ios = _parse_ios(d.pop("ios", UNSET))

        def _parse_android(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        android = _parse_android(d.pop("android", UNSET))

        midnight_min_client_version = cls(
            extension=extension,
            ios=ios,
            android=android,
        )

        midnight_min_client_version.additional_properties = d
        return midnight_min_client_version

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
