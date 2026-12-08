from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_open_lot import MarketDataOpenLot


T = TypeVar("T", bound="MarketDataLossHarvestToken")


@_attrs_define
class MarketDataLossHarvestToken:
    """A held token with bought lots below their cost at today's price.

    Attributes:
        unit (str | Unset):
        display_name (str | Unset):
        held_quantity (float | Unset):
        current_price_ada (float | Unset):
        quantity_at_loss (float | Unset):
        cost_of_quantity_at_loss_ada (float | Unset):
        unrealized_loss_ada (float | Unset):
        realized_if_sold_ada (float | Unset):
        lots_at_loss (list[MarketDataOpenLot] | Unset):
    """

    unit: str | Unset = UNSET
    display_name: str | Unset = UNSET
    held_quantity: float | Unset = UNSET
    current_price_ada: float | Unset = UNSET
    quantity_at_loss: float | Unset = UNSET
    cost_of_quantity_at_loss_ada: float | Unset = UNSET
    unrealized_loss_ada: float | Unset = UNSET
    realized_if_sold_ada: float | Unset = UNSET
    lots_at_loss: list[MarketDataOpenLot] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit = self.unit

        display_name = self.display_name

        held_quantity = self.held_quantity

        current_price_ada = self.current_price_ada

        quantity_at_loss = self.quantity_at_loss

        cost_of_quantity_at_loss_ada = self.cost_of_quantity_at_loss_ada

        unrealized_loss_ada = self.unrealized_loss_ada

        realized_if_sold_ada = self.realized_if_sold_ada

        lots_at_loss: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lots_at_loss, Unset):
            lots_at_loss = []
            for lots_at_loss_item_data in self.lots_at_loss:
                lots_at_loss_item = lots_at_loss_item_data.to_dict()
                lots_at_loss.append(lots_at_loss_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unit is not UNSET:
            field_dict["unit"] = unit
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if held_quantity is not UNSET:
            field_dict["heldQuantity"] = held_quantity
        if current_price_ada is not UNSET:
            field_dict["currentPriceAda"] = current_price_ada
        if quantity_at_loss is not UNSET:
            field_dict["quantityAtLoss"] = quantity_at_loss
        if cost_of_quantity_at_loss_ada is not UNSET:
            field_dict["costOfQuantityAtLossAda"] = cost_of_quantity_at_loss_ada
        if unrealized_loss_ada is not UNSET:
            field_dict["unrealizedLossAda"] = unrealized_loss_ada
        if realized_if_sold_ada is not UNSET:
            field_dict["realizedIfSoldAda"] = realized_if_sold_ada
        if lots_at_loss is not UNSET:
            field_dict["lotsAtLoss"] = lots_at_loss

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_open_lot import MarketDataOpenLot

        d = dict(src_dict)
        unit = d.pop("unit", UNSET)

        display_name = d.pop("displayName", UNSET)

        held_quantity = d.pop("heldQuantity", UNSET)

        current_price_ada = d.pop("currentPriceAda", UNSET)

        quantity_at_loss = d.pop("quantityAtLoss", UNSET)

        cost_of_quantity_at_loss_ada = d.pop("costOfQuantityAtLossAda", UNSET)

        unrealized_loss_ada = d.pop("unrealizedLossAda", UNSET)

        realized_if_sold_ada = d.pop("realizedIfSoldAda", UNSET)

        _lots_at_loss = d.pop("lotsAtLoss", UNSET)
        lots_at_loss: list[MarketDataOpenLot] | Unset = UNSET
        if _lots_at_loss is not UNSET:
            lots_at_loss = []
            for lots_at_loss_item_data in _lots_at_loss:
                lots_at_loss_item = MarketDataOpenLot.from_dict(lots_at_loss_item_data)

                lots_at_loss.append(lots_at_loss_item)

        market_data_loss_harvest_token = cls(
            unit=unit,
            display_name=display_name,
            held_quantity=held_quantity,
            current_price_ada=current_price_ada,
            quantity_at_loss=quantity_at_loss,
            cost_of_quantity_at_loss_ada=cost_of_quantity_at_loss_ada,
            unrealized_loss_ada=unrealized_loss_ada,
            realized_if_sold_ada=realized_if_sold_ada,
            lots_at_loss=lots_at_loss,
        )

        market_data_loss_harvest_token.additional_properties = d
        return market_data_loss_harvest_token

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
