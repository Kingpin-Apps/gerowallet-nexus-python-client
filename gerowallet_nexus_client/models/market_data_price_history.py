from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_price_history_source import MarketDataPriceHistorySource
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataPriceHistory")


@_attrs_define
class MarketDataPriceHistory:
    """
    Attributes:
        id (int | None | Unset):
        asset_id (None | str | Unset):
        dex (None | str | Unset):
        price_ada (float | None | Unset):
        price_usd (float | None | Unset):
        volume (float | None | Unset):
        tvl (float | None | Unset):
        timestamp (datetime.datetime | None | Unset):
        slot (int | None | Unset):
        source (MarketDataPriceHistorySource | Unset):
    """

    id: int | None | Unset = UNSET
    asset_id: None | str | Unset = UNSET
    dex: None | str | Unset = UNSET
    price_ada: float | None | Unset = UNSET
    price_usd: float | None | Unset = UNSET
    volume: float | None | Unset = UNSET
    tvl: float | None | Unset = UNSET
    timestamp: datetime.datetime | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    source: MarketDataPriceHistorySource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        else:
            asset_id = self.asset_id

        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        price_ada: float | None | Unset
        if isinstance(self.price_ada, Unset):
            price_ada = UNSET
        else:
            price_ada = self.price_ada

        price_usd: float | None | Unset
        if isinstance(self.price_usd, Unset):
            price_usd = UNSET
        else:
            price_usd = self.price_usd

        volume: float | None | Unset
        if isinstance(self.volume, Unset):
            volume = UNSET
        else:
            volume = self.volume

        tvl: float | None | Unset
        if isinstance(self.tvl, Unset):
            tvl = UNSET
        else:
            tvl = self.tvl

        timestamp: None | str | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        elif isinstance(self.timestamp, datetime.datetime):
            timestamp = self.timestamp.isoformat()
        else:
            timestamp = self.timestamp

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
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

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_id = _parse_asset_id(d.pop("assetId", UNSET))

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_ada = _parse_price_ada(d.pop("priceAda", UNSET))

        def _parse_price_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_usd = _parse_price_usd(d.pop("priceUsd", UNSET))

        def _parse_volume(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume = _parse_volume(d.pop("volume", UNSET))

        def _parse_tvl(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tvl = _parse_tvl(d.pop("tvl", UNSET))

        def _parse_timestamp(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                timestamp_type_0 = datetime.datetime.fromisoformat(data)

                return timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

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
