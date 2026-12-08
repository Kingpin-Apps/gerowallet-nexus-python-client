from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Key")


@_attrs_define
class Key:
    """Which key this is. Never the key itself, only its public prefix.

    Attributes:
        prefix (str | Unset): The key's public prefix, the same value the dashboard shows. Example: nxs_ab12cd34.
        public_partner (bool | Unset): True when this is a public partner key (widget surface, origin-bound). False for
            an ordinary API key.
        preview (bool | Unset): True for an ephemeral dashboard widget-preview token.
        enabled (bool | Unset): False when the key has been revoked or suspended.
        network (str | Unset): The network the key is scoped to. Example: CARDANO_MAINNET.
    """

    prefix: str | Unset = UNSET
    public_partner: bool | Unset = UNSET
    preview: bool | Unset = UNSET
    enabled: bool | Unset = UNSET
    network: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        prefix = self.prefix

        public_partner = self.public_partner

        preview = self.preview

        enabled = self.enabled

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
        prefix = d.pop("prefix", UNSET)

        public_partner = d.pop("publicPartner", UNSET)

        preview = d.pop("preview", UNSET)

        enabled = d.pop("enabled", UNSET)

        network = d.pop("network", UNSET)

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
