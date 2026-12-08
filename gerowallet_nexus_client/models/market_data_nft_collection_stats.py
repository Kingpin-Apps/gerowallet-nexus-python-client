from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataNftCollectionStats")


@_attrs_define
class MarketDataNftCollectionStats:
    """
    Attributes:
        policy_id (str | Unset):
        floor_price_lovelace (int | Unset):
        last_sale_price_lovelace (int | Unset):
        total_volume_lovelace (int | Unset):
        sale_count (int | Unset):
        updated_at (datetime.datetime | Unset):
        name (str | Unset):
        image_url (str | Unset):
        description (str | Unset):
    """

    policy_id: str | Unset = UNSET
    floor_price_lovelace: int | Unset = UNSET
    last_sale_price_lovelace: int | Unset = UNSET
    total_volume_lovelace: int | Unset = UNSET
    sale_count: int | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    name: str | Unset = UNSET
    image_url: str | Unset = UNSET
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_id = self.policy_id

        floor_price_lovelace = self.floor_price_lovelace

        last_sale_price_lovelace = self.last_sale_price_lovelace

        total_volume_lovelace = self.total_volume_lovelace

        sale_count = self.sale_count

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        name = self.name

        image_url = self.image_url

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_id is not UNSET:
            field_dict["policyId"] = policy_id
        if floor_price_lovelace is not UNSET:
            field_dict["floorPriceLovelace"] = floor_price_lovelace
        if last_sale_price_lovelace is not UNSET:
            field_dict["lastSalePriceLovelace"] = last_sale_price_lovelace
        if total_volume_lovelace is not UNSET:
            field_dict["totalVolumeLovelace"] = total_volume_lovelace
        if sale_count is not UNSET:
            field_dict["saleCount"] = sale_count
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if name is not UNSET:
            field_dict["name"] = name
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_id = d.pop("policyId", UNSET)

        floor_price_lovelace = d.pop("floorPriceLovelace", UNSET)

        last_sale_price_lovelace = d.pop("lastSalePriceLovelace", UNSET)

        total_volume_lovelace = d.pop("totalVolumeLovelace", UNSET)

        sale_count = d.pop("saleCount", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        name = d.pop("name", UNSET)

        image_url = d.pop("imageUrl", UNSET)

        description = d.pop("description", UNSET)

        market_data_nft_collection_stats = cls(
            policy_id=policy_id,
            floor_price_lovelace=floor_price_lovelace,
            last_sale_price_lovelace=last_sale_price_lovelace,
            total_volume_lovelace=total_volume_lovelace,
            sale_count=sale_count,
            updated_at=updated_at,
            name=name,
            image_url=image_url,
            description=description,
        )

        market_data_nft_collection_stats.additional_properties = d
        return market_data_nft_collection_stats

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
