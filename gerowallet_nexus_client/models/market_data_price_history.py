from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_price_history_source import MarketDataPriceHistorySource
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataPriceHistory")


@_attrs_define
class MarketDataPriceHistory:
    """
    Attributes:
        id (int | Unset):
        asset_id (str | Unset):
        dex (str | Unset):
        price_ada (float | Unset):
        price_usd (float | Unset):
        volume (float | Unset):
        tvl (float | Unset):
        timestamp (datetime.datetime | Unset):
        slot (int | Unset):
        source (MarketDataPriceHistorySource | Unset):
    """

    id: int | Unset = UNSET
    asset_id: str | Unset = UNSET
    dex: str | Unset = UNSET
    price_ada: float | Unset = UNSET
    price_usd: float | Unset = UNSET
    volume: float | Unset = UNSET
    tvl: float | Unset = UNSET
    timestamp: datetime.datetime | Unset = UNSET
    slot: int | Unset = UNSET
    source: MarketDataPriceHistorySource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        asset_id = self.asset_id

        dex = self.dex

        price_ada = self.price_ada

        price_usd = self.price_usd

        volume = self.volume

        tvl = self.tvl

        timestamp: str | Unset = UNSET
        if not isinstance(self.timestamp, Unset):
            timestamp = self.timestamp.isoformat()

        slot = self.slot

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if dex is not UNSET:
            field_dict["dex"] = dex
        if price_ada is not UNSET:
            field_dict["priceAda"] = price_ada
        if price_usd is not UNSET:
            field_dict["priceUsd"] = price_usd
        if volume is not UNSET:
            field_dict["volume"] = volume
        if tvl is not UNSET:
            field_dict["tvl"] = tvl
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if slot is not UNSET:
            field_dict["slot"] = slot
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        asset_id = d.pop("assetId", UNSET)

        dex = d.pop("dex", UNSET)

        price_ada = d.pop("priceAda", UNSET)

        price_usd = d.pop("priceUsd", UNSET)

        volume = d.pop("volume", UNSET)

        tvl = d.pop("tvl", UNSET)

        _timestamp = d.pop("timestamp", UNSET)
        timestamp: datetime.datetime | Unset
        if isinstance(_timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = datetime.datetime.fromisoformat(_timestamp)

        slot = d.pop("slot", UNSET)

        _source = d.pop("source", UNSET)
        source: MarketDataPriceHistorySource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = MarketDataPriceHistorySource(_source)

        market_data_price_history = cls(
            id=id,
            asset_id=asset_id,
            dex=dex,
            price_ada=price_ada,
            price_usd=price_usd,
            volume=volume,
            tvl=tvl,
            timestamp=timestamp,
            slot=slot,
            source=source,
        )

        market_data_price_history.additional_properties = d
        return market_data_price_history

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
