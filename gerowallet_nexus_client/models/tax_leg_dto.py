from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaxLegDto")


@_attrs_define
class TaxLegDto:
    """One unit moving into or out of the wallet within an event.

    Attributes:
        direction (str | Unset): "in" (into the wallet) or "out" (out of it) Example: in.
        unit (str | Unset): "lovelace", or policy id followed by asset name hex Example: lovelace.
        ticker (None | str | Unset): The token's ticker, or null when unknown Example: ADA.
        decimals (int | None | Unset): The token's decimals, or null when unknown Example: 6.
        quantity_raw (str | Unset): The raw on-chain quantity, never negative (the direction carries the sign) Example:
            1500000.
        quantity (str | Unset): quantityRaw divided by 10^decimals, exact; equal to quantityRaw when the decimals are
            unknown Example: 1.500000.
        value_ada (None | str | Unset): Value in ADA as an exact decimal string, or null when not valued Example: 1.5.
        value_fiat (None | str | Unset): Value in the response currency as an exact decimal string, or null when not
            valued Example: 0.987654321.
        price_quality (None | str | Unset): TRADE_PRICE, POOL_PRICE, STALE_POOL_PRICE, ADA or NO_PRICE; null when the
            leg is never valued Example: ADA.
        price_time (None | str | Unset): When the price sample was taken (ISO 8601, UTC), or null
    """

    direction: str | Unset = UNSET
    unit: str | Unset = UNSET
    ticker: None | str | Unset = UNSET
    decimals: int | None | Unset = UNSET
    quantity_raw: str | Unset = UNSET
    quantity: str | Unset = UNSET
    value_ada: None | str | Unset = UNSET
    value_fiat: None | str | Unset = UNSET
    price_quality: None | str | Unset = UNSET
    price_time: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        direction = self.direction

        unit = self.unit

        ticker: None | str | Unset
        if isinstance(self.ticker, Unset):
            ticker = UNSET
        else:
            ticker = self.ticker

        decimals: int | None | Unset
        if isinstance(self.decimals, Unset):
            decimals = UNSET
        else:
            decimals = self.decimals

        quantity_raw = self.quantity_raw

        quantity = self.quantity

        value_ada: None | str | Unset
        if isinstance(self.value_ada, Unset):
            value_ada = UNSET
        else:
            value_ada = self.value_ada

        value_fiat: None | str | Unset
        if isinstance(self.value_fiat, Unset):
            value_fiat = UNSET
        else:
            value_fiat = self.value_fiat

        price_quality: None | str | Unset
        if isinstance(self.price_quality, Unset):
            price_quality = UNSET
        else:
            price_quality = self.price_quality

        price_time: None | str | Unset
        if isinstance(self.price_time, Unset):
            price_time = UNSET
        else:
            price_time = self.price_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if direction is not UNSET:
            field_dict["direction"] = direction
        if unit is not UNSET:
            field_dict["unit"] = unit
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if quantity_raw is not UNSET:
            field_dict["quantityRaw"] = quantity_raw
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if value_ada is not UNSET:
            field_dict["valueAda"] = value_ada
        if value_fiat is not UNSET:
            field_dict["valueFiat"] = value_fiat
        if price_quality is not UNSET:
            field_dict["priceQuality"] = price_quality
        if price_time is not UNSET:
            field_dict["priceTime"] = price_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        direction = d.pop("direction", UNSET)

        unit = d.pop("unit", UNSET)

        def _parse_ticker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticker = _parse_ticker(d.pop("ticker", UNSET))

        def _parse_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decimals = _parse_decimals(d.pop("decimals", UNSET))

        quantity_raw = d.pop("quantityRaw", UNSET)

        quantity = d.pop("quantity", UNSET)

        def _parse_value_ada(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value_ada = _parse_value_ada(d.pop("valueAda", UNSET))

        def _parse_value_fiat(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value_fiat = _parse_value_fiat(d.pop("valueFiat", UNSET))

        def _parse_price_quality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_quality = _parse_price_quality(d.pop("priceQuality", UNSET))

        def _parse_price_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_time = _parse_price_time(d.pop("priceTime", UNSET))

        tax_leg_dto = cls(
            direction=direction,
            unit=unit,
            ticker=ticker,
            decimals=decimals,
            quantity_raw=quantity_raw,
            quantity=quantity,
            value_ada=value_ada,
            value_fiat=value_fiat,
            price_quality=price_quality,
            price_time=price_time,
        )

        tax_leg_dto.additional_properties = d
        return tax_leg_dto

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
