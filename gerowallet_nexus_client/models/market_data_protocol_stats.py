from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataProtocolStats")


@_attrs_define
class MarketDataProtocolStats:
    """
    Attributes:
        dex (None | str | Unset):
        tvl_ada (float | None | Unset):
        pools (int | None | Unset):
        volume_ada (float | None | Unset):
        organic_volume_ada (float | None | Unset):
        trades (int | None | Unset):
        previous_volume_ada (float | None | Unset):
        previous_trades (int | None | Unset):
    """

    dex: None | str | Unset = UNSET
    tvl_ada: float | None | Unset = UNSET
    pools: int | None | Unset = UNSET
    volume_ada: float | None | Unset = UNSET
    organic_volume_ada: float | None | Unset = UNSET
    trades: int | None | Unset = UNSET
    previous_volume_ada: float | None | Unset = UNSET
    previous_trades: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        tvl_ada: float | None | Unset
        if isinstance(self.tvl_ada, Unset):
            tvl_ada = UNSET
        else:
            tvl_ada = self.tvl_ada

        pools: int | None | Unset
        if isinstance(self.pools, Unset):
            pools = UNSET
        else:
            pools = self.pools

        volume_ada: float | None | Unset
        if isinstance(self.volume_ada, Unset):
            volume_ada = UNSET
        else:
            volume_ada = self.volume_ada

        organic_volume_ada: float | None | Unset
        if isinstance(self.organic_volume_ada, Unset):
            organic_volume_ada = UNSET
        else:
            organic_volume_ada = self.organic_volume_ada

        trades: int | None | Unset
        if isinstance(self.trades, Unset):
            trades = UNSET
        else:
            trades = self.trades

        previous_volume_ada: float | None | Unset
        if isinstance(self.previous_volume_ada, Unset):
            previous_volume_ada = UNSET
        else:
            previous_volume_ada = self.previous_volume_ada

        previous_trades: int | None | Unset
        if isinstance(self.previous_trades, Unset):
            previous_trades = UNSET
        else:
            previous_trades = self.previous_trades

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dex is not UNSET:
            field_dict["dex"] = dex
        if tvl_ada is not UNSET:
            field_dict["tvlAda"] = tvl_ada
        if pools is not UNSET:
            field_dict["pools"] = pools
        if volume_ada is not UNSET:
            field_dict["volumeAda"] = volume_ada
        if organic_volume_ada is not UNSET:
            field_dict["organicVolumeAda"] = organic_volume_ada
        if trades is not UNSET:
            field_dict["trades"] = trades
        if previous_volume_ada is not UNSET:
            field_dict["previousVolumeAda"] = previous_volume_ada
        if previous_trades is not UNSET:
            field_dict["previousTrades"] = previous_trades

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_tvl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tvl_ada = _parse_tvl_ada(d.pop("tvlAda", UNSET))

        def _parse_pools(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pools = _parse_pools(d.pop("pools", UNSET))

        def _parse_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume_ada = _parse_volume_ada(d.pop("volumeAda", UNSET))

        def _parse_organic_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        organic_volume_ada = _parse_organic_volume_ada(d.pop("organicVolumeAda", UNSET))

        def _parse_trades(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trades = _parse_trades(d.pop("trades", UNSET))

        def _parse_previous_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        previous_volume_ada = _parse_previous_volume_ada(d.pop("previousVolumeAda", UNSET))

        def _parse_previous_trades(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        previous_trades = _parse_previous_trades(d.pop("previousTrades", UNSET))

        market_data_protocol_stats = cls(
            dex=dex,
            tvl_ada=tvl_ada,
            pools=pools,
            volume_ada=volume_ada,
            organic_volume_ada=organic_volume_ada,
            trades=trades,
            previous_volume_ada=previous_volume_ada,
            previous_trades=previous_trades,
        )

        market_data_protocol_stats.additional_properties = d
        return market_data_protocol_stats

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
