from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Trade")


@_attrs_define
class Trade:
    """
    Attributes:
        trade_kind (None | str | Unset): ORDER_FILL, DIRECT_SWAP or LAUNCHPAD
        venues (list[str] | None | Unset): The exchanges it went through, possibly empty
        trade_price_ada (None | str | Unset): Executed price in ADA as an exact decimal string, or null
    """

    trade_kind: None | str | Unset = UNSET
    venues: list[str] | None | Unset = UNSET
    trade_price_ada: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        trade_kind: None | str | Unset
        if isinstance(self.trade_kind, Unset):
            trade_kind = UNSET
        else:
            trade_kind = self.trade_kind

        venues: list[str] | None | Unset
        if isinstance(self.venues, Unset):
            venues = UNSET
        elif isinstance(self.venues, list):
            venues = self.venues

        else:
            venues = self.venues

        trade_price_ada: None | str | Unset
        if isinstance(self.trade_price_ada, Unset):
            trade_price_ada = UNSET
        else:
            trade_price_ada = self.trade_price_ada

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if trade_kind is not UNSET:
            field_dict["tradeKind"] = trade_kind
        if venues is not UNSET:
            field_dict["venues"] = venues
        if trade_price_ada is not UNSET:
            field_dict["tradePriceAda"] = trade_price_ada

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_trade_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_kind = _parse_trade_kind(d.pop("tradeKind", UNSET))

        def _parse_venues(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                venues_type_0 = cast(list[str], data)

                return venues_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        venues = _parse_venues(d.pop("venues", UNSET))

        def _parse_trade_price_ada(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_price_ada = _parse_trade_price_ada(d.pop("tradePriceAda", UNSET))

        trade = cls(
            trade_kind=trade_kind,
            venues=venues,
            trade_price_ada=trade_price_ada,
        )

        trade.additional_properties = d
        return trade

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
