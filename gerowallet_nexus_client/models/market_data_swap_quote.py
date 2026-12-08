from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataSwapQuote")


@_attrs_define
class MarketDataSwapQuote:
    """
    Attributes:
        pool_id (None | str | Unset):
        dex (None | str | Unset):
        token_in (None | str | Unset):
        token_out (None | str | Unset):
        amount_in (int | None | Unset):
        amount_out (int | None | Unset):
        spot_price (float | None | Unset):
        execution_price (float | None | Unset):
        price_impact (float | None | Unset):
        fee_percent (float | None | Unset):
    """

    pool_id: None | str | Unset = UNSET
    dex: None | str | Unset = UNSET
    token_in: None | str | Unset = UNSET
    token_out: None | str | Unset = UNSET
    amount_in: int | None | Unset = UNSET
    amount_out: int | None | Unset = UNSET
    spot_price: float | None | Unset = UNSET
    execution_price: float | None | Unset = UNSET
    price_impact: float | None | Unset = UNSET
    fee_percent: float | None | Unset = UNSET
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

        amount_out: int | None | Unset
        if isinstance(self.amount_out, Unset):
            amount_out = UNSET
        else:
            amount_out = self.amount_out

        spot_price: float | None | Unset
        if isinstance(self.spot_price, Unset):
            spot_price = UNSET
        else:
            spot_price = self.spot_price

        execution_price: float | None | Unset
        if isinstance(self.execution_price, Unset):
            execution_price = UNSET
        else:
            execution_price = self.execution_price

        price_impact: float | None | Unset
        if isinstance(self.price_impact, Unset):
            price_impact = UNSET
        else:
            price_impact = self.price_impact

        fee_percent: float | None | Unset
        if isinstance(self.fee_percent, Unset):
            fee_percent = UNSET
        else:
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

        def _parse_amount_out(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        amount_out = _parse_amount_out(d.pop("amountOut", UNSET))

        def _parse_spot_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        spot_price = _parse_spot_price(d.pop("spotPrice", UNSET))

        def _parse_execution_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        execution_price = _parse_execution_price(d.pop("executionPrice", UNSET))

        def _parse_price_impact(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_impact = _parse_price_impact(d.pop("priceImpact", UNSET))

        def _parse_fee_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fee_percent = _parse_fee_percent(d.pop("feePercent", UNSET))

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
