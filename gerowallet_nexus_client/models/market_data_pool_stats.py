from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataPoolStats")


@_attrs_define
class MarketDataPoolStats:
    """
    Attributes:
        pool_id (None | str | Unset):
        dex (None | str | Unset):
        token_a (None | str | Unset):
        token_b (None | str | Unset):
        tvl_ada (float | None | Unset):
        volume_ada (float | None | Unset):
        trades (int | None | Unset):
        fees_ada (float | None | Unset):
        fee_apr_pct (float | None | Unset):
    """

    pool_id: None | str | Unset = UNSET
    dex: None | str | Unset = UNSET
    token_a: None | str | Unset = UNSET
    token_b: None | str | Unset = UNSET
    tvl_ada: float | None | Unset = UNSET
    volume_ada: float | None | Unset = UNSET
    trades: int | None | Unset = UNSET
    fees_ada: float | None | Unset = UNSET
    fee_apr_pct: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        token_a: None | str | Unset
        if isinstance(self.token_a, Unset):
            token_a = UNSET
        else:
            token_a = self.token_a

        token_b: None | str | Unset
        if isinstance(self.token_b, Unset):
            token_b = UNSET
        else:
            token_b = self.token_b

        tvl_ada: float | None | Unset
        if isinstance(self.tvl_ada, Unset):
            tvl_ada = UNSET
        else:
            tvl_ada = self.tvl_ada

        volume_ada: float | None | Unset
        if isinstance(self.volume_ada, Unset):
            volume_ada = UNSET
        else:
            volume_ada = self.volume_ada

        trades: int | None | Unset
        if isinstance(self.trades, Unset):
            trades = UNSET
        else:
            trades = self.trades

        fees_ada: float | None | Unset
        if isinstance(self.fees_ada, Unset):
            fees_ada = UNSET
        else:
            fees_ada = self.fees_ada

        fee_apr_pct: float | None | Unset
        if isinstance(self.fee_apr_pct, Unset):
            fee_apr_pct = UNSET
        else:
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

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_token_a(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_a = _parse_token_a(d.pop("tokenA", UNSET))

        def _parse_token_b(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_b = _parse_token_b(d.pop("tokenB", UNSET))

        def _parse_tvl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tvl_ada = _parse_tvl_ada(d.pop("tvlAda", UNSET))

        def _parse_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume_ada = _parse_volume_ada(d.pop("volumeAda", UNSET))

        def _parse_trades(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trades = _parse_trades(d.pop("trades", UNSET))

        def _parse_fees_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fees_ada = _parse_fees_ada(d.pop("feesAda", UNSET))

        def _parse_fee_apr_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fee_apr_pct = _parse_fee_apr_pct(d.pop("feeAprPct", UNSET))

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
