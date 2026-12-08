from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataAdaPrice")


@_attrs_define
class MarketDataAdaPrice:
    """
    Attributes:
        price_usd (float | Unset):
        price_eur (float | Unset):
        price_change_24_h (float | Unset):
        price_change_24_h_eur (float | Unset):
        market_cap (float | Unset):
        volume24h (float | Unset):
        updated_at (datetime.datetime | Unset):
    """

    price_usd: float | Unset = UNSET
    price_eur: float | Unset = UNSET
    price_change_24_h: float | Unset = UNSET
    price_change_24_h_eur: float | Unset = UNSET
    market_cap: float | Unset = UNSET
    volume24h: float | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price_usd = self.price_usd

        price_eur = self.price_eur

        price_change_24_h = self.price_change_24_h

        price_change_24_h_eur = self.price_change_24_h_eur

        market_cap = self.market_cap

        volume24h = self.volume24h

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if price_usd is not UNSET:
            field_dict["priceUsd"] = price_usd
        if price_eur is not UNSET:
            field_dict["priceEur"] = price_eur
        if price_change_24_h is not UNSET:
            field_dict["priceChange24h"] = price_change_24_h
        if price_change_24_h_eur is not UNSET:
            field_dict["priceChange24hEur"] = price_change_24_h_eur
        if market_cap is not UNSET:
            field_dict["marketCap"] = market_cap
        if volume24h is not UNSET:
            field_dict["volume24h"] = volume24h
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        price_usd = d.pop("priceUsd", UNSET)

        price_eur = d.pop("priceEur", UNSET)

        price_change_24_h = d.pop("priceChange24h", UNSET)

        price_change_24_h_eur = d.pop("priceChange24hEur", UNSET)

        market_cap = d.pop("marketCap", UNSET)

        volume24h = d.pop("volume24h", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        market_data_ada_price = cls(
            price_usd=price_usd,
            price_eur=price_eur,
            price_change_24_h=price_change_24_h,
            price_change_24_h_eur=price_change_24_h_eur,
            market_cap=market_cap,
            volume24h=volume24h,
            updated_at=updated_at,
        )

        market_data_ada_price.additional_properties = d
        return market_data_ada_price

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
