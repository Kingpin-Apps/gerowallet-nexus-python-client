from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataAdaPrice")


@_attrs_define
class MarketDataAdaPrice:
    """
    Attributes:
        price_usd (float | None | Unset):
        price_eur (float | None | Unset):
        price_change_24_h (float | None | Unset):
        price_change_24_h_eur (float | None | Unset):
        market_cap (float | None | Unset):
        volume24h (float | None | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    price_usd: float | None | Unset = UNSET
    price_eur: float | None | Unset = UNSET
    price_change_24_h: float | None | Unset = UNSET
    price_change_24_h_eur: float | None | Unset = UNSET
    market_cap: float | None | Unset = UNSET
    volume24h: float | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price_usd: float | None | Unset
        if isinstance(self.price_usd, Unset):
            price_usd = UNSET
        else:
            price_usd = self.price_usd

        price_eur: float | None | Unset
        if isinstance(self.price_eur, Unset):
            price_eur = UNSET
        else:
            price_eur = self.price_eur

        price_change_24_h: float | None | Unset
        if isinstance(self.price_change_24_h, Unset):
            price_change_24_h = UNSET
        else:
            price_change_24_h = self.price_change_24_h

        price_change_24_h_eur: float | None | Unset
        if isinstance(self.price_change_24_h_eur, Unset):
            price_change_24_h_eur = UNSET
        else:
            price_change_24_h_eur = self.price_change_24_h_eur

        market_cap: float | None | Unset
        if isinstance(self.market_cap, Unset):
            market_cap = UNSET
        else:
            market_cap = self.market_cap

        volume24h: float | None | Unset
        if isinstance(self.volume24h, Unset):
            volume24h = UNSET
        else:
            volume24h = self.volume24h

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

        def _parse_price_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_usd = _parse_price_usd(d.pop("priceUsd", UNSET))

        def _parse_price_eur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_eur = _parse_price_eur(d.pop("priceEur", UNSET))

        def _parse_price_change_24_h(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_24_h = _parse_price_change_24_h(d.pop("priceChange24h", UNSET))

        def _parse_price_change_24_h_eur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_24_h_eur = _parse_price_change_24_h_eur(d.pop("priceChange24hEur", UNSET))

        def _parse_market_cap(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        market_cap = _parse_market_cap(d.pop("marketCap", UNSET))

        def _parse_volume24h(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume24h = _parse_volume24h(d.pop("volume24h", UNSET))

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
