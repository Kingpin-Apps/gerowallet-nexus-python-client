from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetMetadataDto")


@_attrs_define
class AssetMetadataDto:
    """
    Attributes:
        name (str | Unset):
        description (str | Unset):
        ticker (str | Unset):
        url (str | Unset):
        logo (str | Unset):
        decimals (int | Unset):
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    ticker: str | Unset = UNSET
    url: str | Unset = UNSET
    logo: str | Unset = UNSET
    decimals: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        ticker = self.ticker

        url = self.url

        logo = self.logo

        decimals = self.decimals

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if url is not UNSET:
            field_dict["url"] = url
        if logo is not UNSET:
            field_dict["logo"] = logo
        if decimals is not UNSET:
            field_dict["decimals"] = decimals

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        ticker = d.pop("ticker", UNSET)

        url = d.pop("url", UNSET)

        logo = d.pop("logo", UNSET)

        decimals = d.pop("decimals", UNSET)

        asset_metadata_dto = cls(
            name=name,
            description=description,
            ticker=ticker,
            url=url,
            logo=logo,
            decimals=decimals,
        )

        asset_metadata_dto.additional_properties = d
        return asset_metadata_dto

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
