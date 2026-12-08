from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataOrderBookLevel")


@_attrs_define
class MarketDataOrderBookLevel:
    """
    Attributes:
        price (float | Unset):
        size (int | Unset):
        depth_percent (float | Unset):
    """

    price: float | Unset = UNSET
    size: int | Unset = UNSET
    depth_percent: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price = self.price

        size = self.size

        depth_percent = self.depth_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if price is not UNSET:
            field_dict["price"] = price
        if size is not UNSET:
            field_dict["size"] = size
        if depth_percent is not UNSET:
            field_dict["depthPercent"] = depth_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        price = d.pop("price", UNSET)

        size = d.pop("size", UNSET)

        depth_percent = d.pop("depthPercent", UNSET)

        market_data_order_book_level = cls(
            price=price,
            size=size,
            depth_percent=depth_percent,
        )

        market_data_order_book_level.additional_properties = d
        return market_data_order_book_level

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
