from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataPoolStats")


@_attrs_define
class MarketDataPoolStats:
    """
    Attributes:
        pool_id (str | Unset):
        dex (str | Unset):
        token_a (str | Unset):
        token_b (str | Unset):
        tvl_ada (float | Unset):
        volume_ada (float | Unset):
        trades (int | Unset):
        fees_ada (float | Unset):
        fee_apr_pct (float | Unset):
    """

    pool_id: str | Unset = UNSET
    dex: str | Unset = UNSET
    token_a: str | Unset = UNSET
    token_b: str | Unset = UNSET
    tvl_ada: float | Unset = UNSET
    volume_ada: float | Unset = UNSET
    trades: int | Unset = UNSET
    fees_ada: float | Unset = UNSET
    fee_apr_pct: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        dex = self.dex

        token_a = self.token_a

        token_b = self.token_b

        tvl_ada = self.tvl_ada

        volume_ada = self.volume_ada

        trades = self.trades

        fees_ada = self.fees_ada

        fee_apr_pct = self.fee_apr_pct

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if dex is not UNSET:
            field_dict["dex"] = dex
        if token_a is not UNSET:
            field_dict["tokenA"] = token_a
        if token_b is not UNSET:
            field_dict["tokenB"] = token_b
        if tvl_ada is not UNSET:
            field_dict["tvlAda"] = tvl_ada
        if volume_ada is not UNSET:
            field_dict["volumeAda"] = volume_ada
        if trades is not UNSET:
            field_dict["trades"] = trades
        if fees_ada is not UNSET:
            field_dict["feesAda"] = fees_ada
        if fee_apr_pct is not UNSET:
            field_dict["feeAprPct"] = fee_apr_pct

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pool_id = d.pop("poolId", UNSET)

        dex = d.pop("dex", UNSET)

        token_a = d.pop("tokenA", UNSET)

        token_b = d.pop("tokenB", UNSET)

        tvl_ada = d.pop("tvlAda", UNSET)

        volume_ada = d.pop("volumeAda", UNSET)

        trades = d.pop("trades", UNSET)

        fees_ada = d.pop("feesAda", UNSET)

        fee_apr_pct = d.pop("feeAprPct", UNSET)

        market_data_pool_stats = cls(
            pool_id=pool_id,
            dex=dex,
            token_a=token_a,
            token_b=token_b,
            tvl_ada=tvl_ada,
            volume_ada=volume_ada,
            trades=trades,
            fees_ada=fees_ada,
            fee_apr_pct=fee_apr_pct,
        )

        market_data_pool_stats.additional_properties = d
        return market_data_pool_stats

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
