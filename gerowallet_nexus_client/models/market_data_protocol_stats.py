from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataProtocolStats")


@_attrs_define
class MarketDataProtocolStats:
    """
    Attributes:
        dex (str | Unset):
        tvl_ada (float | Unset):
        pools (int | Unset):
        volume_ada (float | Unset):
        organic_volume_ada (float | Unset):
        trades (int | Unset):
        previous_volume_ada (float | Unset):
        previous_trades (int | Unset):
    """

    dex: str | Unset = UNSET
    tvl_ada: float | Unset = UNSET
    pools: int | Unset = UNSET
    volume_ada: float | Unset = UNSET
    organic_volume_ada: float | Unset = UNSET
    trades: int | Unset = UNSET
    previous_volume_ada: float | Unset = UNSET
    previous_trades: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dex = self.dex

        tvl_ada = self.tvl_ada

        pools = self.pools

        volume_ada = self.volume_ada

        organic_volume_ada = self.organic_volume_ada

        trades = self.trades

        previous_volume_ada = self.previous_volume_ada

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
        dex = d.pop("dex", UNSET)

        tvl_ada = d.pop("tvlAda", UNSET)

        pools = d.pop("pools", UNSET)

        volume_ada = d.pop("volumeAda", UNSET)

        organic_volume_ada = d.pop("organicVolumeAda", UNSET)

        trades = d.pop("trades", UNSET)

        previous_volume_ada = d.pop("previousVolumeAda", UNSET)

        previous_trades = d.pop("previousTrades", UNSET)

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
