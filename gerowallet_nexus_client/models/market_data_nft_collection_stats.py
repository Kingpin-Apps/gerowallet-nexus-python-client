from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataNftCollectionStats")


@_attrs_define
class MarketDataNftCollectionStats:
    """
    Attributes:
        policy_id (None | str | Unset):
        floor_price_lovelace (int | None | Unset):
        last_sale_price_lovelace (int | None | Unset):
        total_volume_lovelace (int | None | Unset):
        sale_count (int | None | Unset):
        updated_at (datetime.datetime | None | Unset):
        name (None | str | Unset):
        image_url (None | str | Unset):
        description (None | str | Unset):
    """

    policy_id: None | str | Unset = UNSET
    floor_price_lovelace: int | None | Unset = UNSET
    last_sale_price_lovelace: int | None | Unset = UNSET
    total_volume_lovelace: int | None | Unset = UNSET
    sale_count: int | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    name: None | str | Unset = UNSET
    image_url: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_id: None | str | Unset
        if isinstance(self.policy_id, Unset):
            policy_id = UNSET
        else:
            policy_id = self.policy_id

        floor_price_lovelace: int | None | Unset
        if isinstance(self.floor_price_lovelace, Unset):
            floor_price_lovelace = UNSET
        else:
            floor_price_lovelace = self.floor_price_lovelace

        last_sale_price_lovelace: int | None | Unset
        if isinstance(self.last_sale_price_lovelace, Unset):
            last_sale_price_lovelace = UNSET
        else:
            last_sale_price_lovelace = self.last_sale_price_lovelace

        total_volume_lovelace: int | None | Unset
        if isinstance(self.total_volume_lovelace, Unset):
            total_volume_lovelace = UNSET
        else:
            total_volume_lovelace = self.total_volume_lovelace

        sale_count: int | None | Unset
        if isinstance(self.sale_count, Unset):
            sale_count = UNSET
        else:
            sale_count = self.sale_count

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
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

        def _parse_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        policy_id = _parse_policy_id(d.pop("policyId", UNSET))

        def _parse_floor_price_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        floor_price_lovelace = _parse_floor_price_lovelace(d.pop("floorPriceLovelace", UNSET))

        def _parse_last_sale_price_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_sale_price_lovelace = _parse_last_sale_price_lovelace(d.pop("lastSalePriceLovelace", UNSET))

        def _parse_total_volume_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_volume_lovelace = _parse_total_volume_lovelace(d.pop("totalVolumeLovelace", UNSET))

        def _parse_sale_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sale_count = _parse_sale_count(d.pop("saleCount", UNSET))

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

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
