from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_aggregator_route_leg_dex import MarketDataAggregatorRouteLegDex
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataAggregatorRouteLeg")


@_attrs_define
class MarketDataAggregatorRouteLeg:
    """One hop of a two-leg route. Present only inside AggregatorRoute.legs.

    Attributes:
        pool_id (str | Unset):
        dex (MarketDataAggregatorRouteLegDex | Unset):
        type_ (str | Unset):
        token_in (str | Unset):
        token_out (str | Unset):
        amount_in (int | Unset):
        expected_out (int | Unset):
        price_impact (float | Unset):
        lp_fee_percent (float | Unset):
        pool_tvl_ada (float | Unset):
    """

    pool_id: str | Unset = UNSET
    dex: MarketDataAggregatorRouteLegDex | Unset = UNSET
    type_: str | Unset = UNSET
    token_in: str | Unset = UNSET
    token_out: str | Unset = UNSET
    amount_in: int | Unset = UNSET
    expected_out: int | Unset = UNSET
    price_impact: float | Unset = UNSET
    lp_fee_percent: float | Unset = UNSET
    pool_tvl_ada: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        dex: str | Unset = UNSET
        if not isinstance(self.dex, Unset):
            dex = self.dex.value

        type_ = self.type_

        token_in = self.token_in

        token_out = self.token_out

        amount_in = self.amount_in

        expected_out = self.expected_out

        price_impact = self.price_impact

        lp_fee_percent = self.lp_fee_percent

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
        pool_id = d.pop("poolId", UNSET)

        _dex = d.pop("dex", UNSET)
        dex: MarketDataAggregatorRouteLegDex | Unset
        if isinstance(_dex, Unset):
            dex = UNSET
        else:
            dex = MarketDataAggregatorRouteLegDex(_dex)

        type_ = d.pop("type", UNSET)

        token_in = d.pop("tokenIn", UNSET)

        token_out = d.pop("tokenOut", UNSET)

        amount_in = d.pop("amountIn", UNSET)

        expected_out = d.pop("expectedOut", UNSET)

        price_impact = d.pop("priceImpact", UNSET)

        lp_fee_percent = d.pop("lpFeePercent", UNSET)

        pool_tvl_ada = d.pop("poolTvlAda", UNSET)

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
