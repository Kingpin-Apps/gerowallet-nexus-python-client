from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_aggregator_route import MarketDataAggregatorRoute


T = TypeVar("T", bound="MarketDataAggregatorQuoteResponse")


@_attrs_define
class MarketDataAggregatorQuoteResponse:
    """
    Attributes:
        routes (list[MarketDataAggregatorRoute] | Unset):
        best_route_index (int | Unset):
    """

    routes: list[MarketDataAggregatorRoute] | Unset = UNSET
    best_route_index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        routes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.routes, Unset):
            routes = []
            for routes_item_data in self.routes:
                routes_item = routes_item_data.to_dict()
                routes.append(routes_item)

        best_route_index = self.best_route_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if routes is not UNSET:
            field_dict["routes"] = routes
        if best_route_index is not UNSET:
            field_dict["bestRouteIndex"] = best_route_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_aggregator_route import MarketDataAggregatorRoute

        d = dict(src_dict)
        _routes = d.pop("routes", UNSET)
        routes: list[MarketDataAggregatorRoute] | Unset = UNSET
        if _routes is not UNSET:
            routes = []
            for routes_item_data in _routes:
                routes_item = MarketDataAggregatorRoute.from_dict(routes_item_data)

                routes.append(routes_item)

        best_route_index = d.pop("bestRouteIndex", UNSET)

        market_data_aggregator_quote_response = cls(
            routes=routes,
            best_route_index=best_route_index,
        )

        market_data_aggregator_quote_response.additional_properties = d
        return market_data_aggregator_quote_response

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
