from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataOpenLot")


@_attrs_define
class MarketDataOpenLot:
    """A bought quantity not yet matched to a sale.

    Attributes:
        quantity (float | Unset):
        cost_per_unit_ada (float | Unset):
        acquired_at (int | Unset):
    """

    quantity: float | Unset = UNSET
    cost_per_unit_ada: float | Unset = UNSET
    acquired_at: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quantity = self.quantity

        cost_per_unit_ada = self.cost_per_unit_ada

        acquired_at = self.acquired_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if cost_per_unit_ada is not UNSET:
            field_dict["costPerUnitAda"] = cost_per_unit_ada
        if acquired_at is not UNSET:
            field_dict["acquiredAt"] = acquired_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quantity = d.pop("quantity", UNSET)

        cost_per_unit_ada = d.pop("costPerUnitAda", UNSET)

        acquired_at = d.pop("acquiredAt", UNSET)

        market_data_open_lot = cls(
            quantity=quantity,
            cost_per_unit_ada=cost_per_unit_ada,
            acquired_at=acquired_at,
        )

        market_data_open_lot.additional_properties = d
        return market_data_open_lot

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
