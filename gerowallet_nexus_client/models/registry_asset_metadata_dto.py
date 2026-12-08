from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RegistryAssetMetadataDto")


@_attrs_define
class RegistryAssetMetadataDto:
    """
    Attributes:
        subject (str | Unset):
        name (str | Unset):
        ticker (str | Unset):
        decimals (int | Unset):
        description (str | Unset):
    """

    subject: str | Unset = UNSET
    name: str | Unset = UNSET
    ticker: str | Unset = UNSET
    decimals: int | Unset = UNSET
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subject = self.subject

        name = self.name

        ticker = self.ticker

        decimals = self.decimals

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if subject is not UNSET:
            field_dict["subject"] = subject
        if name is not UNSET:
            field_dict["name"] = name
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subject = d.pop("subject", UNSET)

        name = d.pop("name", UNSET)

        ticker = d.pop("ticker", UNSET)

        decimals = d.pop("decimals", UNSET)

        description = d.pop("description", UNSET)

        registry_asset_metadata_dto = cls(
            subject=subject,
            name=name,
            ticker=ticker,
            decimals=decimals,
            description=description,
        )

        registry_asset_metadata_dto.additional_properties = d
        return registry_asset_metadata_dto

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
