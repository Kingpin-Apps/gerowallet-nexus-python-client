from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_dex_order import MarketDataDexOrder


T = TypeVar("T", bound="MarketDataOrderHistoryPage")


@_attrs_define
class MarketDataOrderHistoryPage:
    """
    Attributes:
        orders (list[MarketDataDexOrder] | Unset):
        page (int | Unset):
        size (int | Unset):
        total_elements (int | Unset):
        total_pages (int | Unset):
    """

    orders: list[MarketDataDexOrder] | Unset = UNSET
    page: int | Unset = UNSET
    size: int | Unset = UNSET
    total_elements: int | Unset = UNSET
    total_pages: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.orders, Unset):
            orders = []
            for orders_item_data in self.orders:
                orders_item = orders_item_data.to_dict()
                orders.append(orders_item)

        page = self.page

        size = self.size

        total_elements = self.total_elements

        total_pages = self.total_pages

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if orders is not UNSET:
            field_dict["orders"] = orders
        if page is not UNSET:
            field_dict["page"] = page
        if size is not UNSET:
            field_dict["size"] = size
        if total_elements is not UNSET:
            field_dict["totalElements"] = total_elements
        if total_pages is not UNSET:
            field_dict["totalPages"] = total_pages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_dex_order import MarketDataDexOrder

        d = dict(src_dict)
        _orders = d.pop("orders", UNSET)
        orders: list[MarketDataDexOrder] | Unset = UNSET
        if _orders is not UNSET:
            orders = []
            for orders_item_data in _orders:
                orders_item = MarketDataDexOrder.from_dict(orders_item_data)

                orders.append(orders_item)

        page = d.pop("page", UNSET)

        size = d.pop("size", UNSET)

        total_elements = d.pop("totalElements", UNSET)

        total_pages = d.pop("totalPages", UNSET)

        market_data_order_history_page = cls(
            orders=orders,
            page=page,
            size=size,
            total_elements=total_elements,
            total_pages=total_pages,
        )

        market_data_order_history_page.additional_properties = d
        return market_data_order_history_page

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
