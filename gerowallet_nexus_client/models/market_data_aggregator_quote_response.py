from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        routes (list[MarketDataAggregatorRoute] | None | Unset):
        best_route_index (int | None | Unset):
    """

    routes: list[MarketDataAggregatorRoute] | None | Unset = UNSET
    best_route_index: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        routes: list[dict[str, Any]] | None | Unset
        if isinstance(self.routes, Unset):
            routes = UNSET
        elif isinstance(self.routes, list):
            routes = []
            for routes_type_0_item_data in self.routes:
                routes_type_0_item = routes_type_0_item_data.to_dict()
                routes.append(routes_type_0_item)

        else:
            routes = self.routes

        best_route_index: int | None | Unset
        if isinstance(self.best_route_index, Unset):
            best_route_index = UNSET
        else:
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

        def _parse_routes(data: object) -> list[MarketDataAggregatorRoute] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                routes_type_0 = []
                _routes_type_0 = data
                for routes_type_0_item_data in _routes_type_0:
                    routes_type_0_item = MarketDataAggregatorRoute.from_dict(routes_type_0_item_data)

                    routes_type_0.append(routes_type_0_item)

                return routes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataAggregatorRoute] | None | Unset, data)

        routes = _parse_routes(d.pop("routes", UNSET))

        def _parse_best_route_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        best_route_index = _parse_best_route_index(d.pop("bestRouteIndex", UNSET))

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
