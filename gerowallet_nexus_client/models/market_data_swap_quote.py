from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataSwapQuote")


@_attrs_define
class MarketDataSwapQuote:
    """
    Attributes:
        pool_id (str | Unset):
        dex (str | Unset):
        token_in (str | Unset):
        token_out (str | Unset):
        amount_in (int | Unset):
        amount_out (int | Unset):
        spot_price (float | Unset):
        execution_price (float | Unset):
        price_impact (float | Unset):
        fee_percent (float | Unset):
    """

    pool_id: str | Unset = UNSET
    dex: str | Unset = UNSET
    token_in: str | Unset = UNSET
    token_out: str | Unset = UNSET
    amount_in: int | Unset = UNSET
    amount_out: int | Unset = UNSET
    spot_price: float | Unset = UNSET
    execution_price: float | Unset = UNSET
    price_impact: float | Unset = UNSET
    fee_percent: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        dex = self.dex

        token_in = self.token_in

        token_out = self.token_out

        amount_in = self.amount_in

        amount_out = self.amount_out

        spot_price = self.spot_price

        execution_price = self.execution_price

        price_impact = self.price_impact

        fee_percent = self.fee_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if dex is not UNSET:
            field_dict["dex"] = dex
        if token_in is not UNSET:
            field_dict["tokenIn"] = token_in
        if token_out is not UNSET:
            field_dict["tokenOut"] = token_out
        if amount_in is not UNSET:
            field_dict["amountIn"] = amount_in
        if amount_out is not UNSET:
            field_dict["amountOut"] = amount_out
        if spot_price is not UNSET:
            field_dict["spotPrice"] = spot_price
        if execution_price is not UNSET:
            field_dict["executionPrice"] = execution_price
        if price_impact is not UNSET:
            field_dict["priceImpact"] = price_impact
        if fee_percent is not UNSET:
            field_dict["feePercent"] = fee_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pool_id = d.pop("poolId", UNSET)

        dex = d.pop("dex", UNSET)

        token_in = d.pop("tokenIn", UNSET)

        token_out = d.pop("tokenOut", UNSET)

        amount_in = d.pop("amountIn", UNSET)

        amount_out = d.pop("amountOut", UNSET)

        spot_price = d.pop("spotPrice", UNSET)

        execution_price = d.pop("executionPrice", UNSET)

        price_impact = d.pop("priceImpact", UNSET)

        fee_percent = d.pop("feePercent", UNSET)

        market_data_swap_quote = cls(
            pool_id=pool_id,
            dex=dex,
            token_in=token_in,
            token_out=token_out,
            amount_in=amount_in,
            amount_out=amount_out,
            spot_price=spot_price,
            execution_price=execution_price,
            price_impact=price_impact,
            fee_percent=fee_percent,
        )

        market_data_swap_quote.additional_properties = d
        return market_data_swap_quote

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
