from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_aggregator_route_leg_dex import MarketDataAggregatorRouteLegDex
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataAggregatorRouteLeg")


@_attrs_define
class MarketDataAggregatorRouteLeg:
    """One hop of a two-leg route. Present only inside AggregatorRoute.legs.

    Attributes:
        pool_id (None | str | Unset):
        dex (MarketDataAggregatorRouteLegDex | Unset):
        type_ (None | str | Unset):
        token_in (None | str | Unset):
        token_out (None | str | Unset):
        amount_in (int | None | Unset):
        expected_out (int | None | Unset):
        price_impact (float | None | Unset):
        lp_fee_percent (float | None | Unset):
        pool_tvl_ada (float | None | Unset):
    """

    pool_id: None | str | Unset = UNSET
    dex: MarketDataAggregatorRouteLegDex | Unset = UNSET
    type_: None | str | Unset = UNSET
    token_in: None | str | Unset = UNSET
    token_out: None | str | Unset = UNSET
    amount_in: int | None | Unset = UNSET
    expected_out: int | None | Unset = UNSET
    price_impact: float | None | Unset = UNSET
    lp_fee_percent: float | None | Unset = UNSET
    pool_tvl_ada: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        dex: str | Unset = UNSET
        if not isinstance(self.dex, Unset):
            dex = self.dex.value

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        token_in: None | str | Unset
        if isinstance(self.token_in, Unset):
            token_in = UNSET
        else:
            token_in = self.token_in

        token_out: None | str | Unset
        if isinstance(self.token_out, Unset):
            token_out = UNSET
        else:
            token_out = self.token_out

        amount_in: int | None | Unset
        if isinstance(self.amount_in, Unset):
            amount_in = UNSET
        else:
            amount_in = self.amount_in

        expected_out: int | None | Unset
        if isinstance(self.expected_out, Unset):
            expected_out = UNSET
        else:
            expected_out = self.expected_out

        price_impact: float | None | Unset
        if isinstance(self.price_impact, Unset):
            price_impact = UNSET
        else:
            price_impact = self.price_impact

        lp_fee_percent: float | None | Unset
        if isinstance(self.lp_fee_percent, Unset):
            lp_fee_percent = UNSET
        else:
            lp_fee_percent = self.lp_fee_percent

        pool_tvl_ada: float | None | Unset
        if isinstance(self.pool_tvl_ada, Unset):
            pool_tvl_ada = UNSET
        else:
            pool_tvl_ada = self.pool_tvl_ada

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if dex is not UNSET:
            field_dict["dex"] = dex
        if type_ is not UNSET:
            field_dict["type"] = type_
        if token_in is not UNSET:
            field_dict["tokenIn"] = token_in
        if token_out is not UNSET:
            field_dict["tokenOut"] = token_out
        if amount_in is not UNSET:
            field_dict["amountIn"] = amount_in
        if expected_out is not UNSET:
            field_dict["expectedOut"] = expected_out
        if price_impact is not UNSET:
            field_dict["priceImpact"] = price_impact
        if lp_fee_percent is not UNSET:
            field_dict["lpFeePercent"] = lp_fee_percent
        if pool_tvl_ada is not UNSET:
            field_dict["poolTvlAda"] = pool_tvl_ada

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

        _dex = d.pop("dex", UNSET)
        dex: MarketDataAggregatorRouteLegDex | Unset
        if isinstance(_dex, Unset):
            dex = UNSET
        else:
            dex = MarketDataAggregatorRouteLegDex(_dex)

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_token_in(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_in = _parse_token_in(d.pop("tokenIn", UNSET))

        def _parse_token_out(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_out = _parse_token_out(d.pop("tokenOut", UNSET))

        def _parse_amount_in(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        amount_in = _parse_amount_in(d.pop("amountIn", UNSET))

        def _parse_expected_out(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expected_out = _parse_expected_out(d.pop("expectedOut", UNSET))

        def _parse_price_impact(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_impact = _parse_price_impact(d.pop("priceImpact", UNSET))

        def _parse_lp_fee_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lp_fee_percent = _parse_lp_fee_percent(d.pop("lpFeePercent", UNSET))

        def _parse_pool_tvl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pool_tvl_ada = _parse_pool_tvl_ada(d.pop("poolTvlAda", UNSET))

        market_data_aggregator_route_leg = cls(
            pool_id=pool_id,
            dex=dex,
            type_=type_,
            token_in=token_in,
            token_out=token_out,
            amount_in=amount_in,
            expected_out=expected_out,
            price_impact=price_impact,
            lp_fee_percent=lp_fee_percent,
            pool_tvl_ada=pool_tvl_ada,
        )

        market_data_aggregator_route_leg.additional_properties = d
        return market_data_aggregator_route_leg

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
