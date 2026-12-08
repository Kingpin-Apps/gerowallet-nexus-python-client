from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Key")


@_attrs_define
class Key:
    """Which key this is. Never the key itself, only its public prefix.

    Attributes:
        prefix (None | str | Unset): The key's public prefix, the same value the dashboard shows. Example: nxs_ab12cd34.
        public_partner (bool | None | Unset): True when this is a public partner key (widget surface, origin-bound).
            False for an ordinary API key.
        preview (bool | None | Unset): True for an ephemeral dashboard widget-preview token.
        enabled (bool | None | Unset): False when the key has been revoked or suspended.
        network (None | str | Unset): The network the key is scoped to. Example: CARDANO_MAINNET.
    """

    prefix: None | str | Unset = UNSET
    public_partner: bool | None | Unset = UNSET
    preview: bool | None | Unset = UNSET
    enabled: bool | None | Unset = UNSET
    network: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        public_partner: bool | None | Unset
        if isinstance(self.public_partner, Unset):
            public_partner = UNSET
        else:
            public_partner = self.public_partner

        preview: bool | None | Unset
        if isinstance(self.preview, Unset):
            preview = UNSET
        else:
            preview = self.preview

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        network: None | str | Unset
        if isinstance(self.network, Unset):
            network = UNSET
        else:
            network = self.network

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if public_partner is not UNSET:
            field_dict["publicPartner"] = public_partner
        if preview is not UNSET:
            field_dict["preview"] = preview
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if network is not UNSET:
            field_dict["network"] = network

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("prefix", UNSET))

        def _parse_public_partner(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        public_partner = _parse_public_partner(d.pop("publicPartner", UNSET))

        def _parse_preview(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        preview = _parse_preview(d.pop("preview", UNSET))

        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("enabled", UNSET))

        def _parse_network(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        network = _parse_network(d.pop("network", UNSET))

        key = cls(
            prefix=prefix,
            public_partner=public_partner,
            preview=preview,
            enabled=enabled,
            network=network,
        )

        key.additional_properties = d
        return key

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
