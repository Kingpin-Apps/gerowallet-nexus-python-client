from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        unit (None | str | Unset):
        display_name (None | str | Unset):
        held_quantity (float | None | Unset):
        current_price_ada (float | None | Unset):
        quantity_at_loss (float | None | Unset):
        cost_of_quantity_at_loss_ada (float | None | Unset):
        unrealized_loss_ada (float | None | Unset):
        realized_if_sold_ada (float | None | Unset):
        lots_at_loss (list[MarketDataOpenLot] | None | Unset):
    """

    unit: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    held_quantity: float | None | Unset = UNSET
    current_price_ada: float | None | Unset = UNSET
    quantity_at_loss: float | None | Unset = UNSET
    cost_of_quantity_at_loss_ada: float | None | Unset = UNSET
    unrealized_loss_ada: float | None | Unset = UNSET
    realized_if_sold_ada: float | None | Unset = UNSET
    lots_at_loss: list[MarketDataOpenLot] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        held_quantity: float | None | Unset
        if isinstance(self.held_quantity, Unset):
            held_quantity = UNSET
        else:
            held_quantity = self.held_quantity

        current_price_ada: float | None | Unset
        if isinstance(self.current_price_ada, Unset):
            current_price_ada = UNSET
        else:
            current_price_ada = self.current_price_ada

        quantity_at_loss: float | None | Unset
        if isinstance(self.quantity_at_loss, Unset):
            quantity_at_loss = UNSET
        else:
            quantity_at_loss = self.quantity_at_loss

        cost_of_quantity_at_loss_ada: float | None | Unset
        if isinstance(self.cost_of_quantity_at_loss_ada, Unset):
            cost_of_quantity_at_loss_ada = UNSET
        else:
            cost_of_quantity_at_loss_ada = self.cost_of_quantity_at_loss_ada

        unrealized_loss_ada: float | None | Unset
        if isinstance(self.unrealized_loss_ada, Unset):
            unrealized_loss_ada = UNSET
        else:
            unrealized_loss_ada = self.unrealized_loss_ada

        realized_if_sold_ada: float | None | Unset
        if isinstance(self.realized_if_sold_ada, Unset):
            realized_if_sold_ada = UNSET
        else:
            realized_if_sold_ada = self.realized_if_sold_ada

        lots_at_loss: list[dict[str, Any]] | None | Unset
        if isinstance(self.lots_at_loss, Unset):
            lots_at_loss = UNSET
        elif isinstance(self.lots_at_loss, list):
            lots_at_loss = []
            for lots_at_loss_type_0_item_data in self.lots_at_loss:
                lots_at_loss_type_0_item = lots_at_loss_type_0_item_data.to_dict()
                lots_at_loss.append(lots_at_loss_type_0_item)

        else:
            lots_at_loss = self.lots_at_loss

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

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        def _parse_held_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        held_quantity = _parse_held_quantity(d.pop("heldQuantity", UNSET))

        def _parse_current_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_price_ada = _parse_current_price_ada(d.pop("currentPriceAda", UNSET))

        def _parse_quantity_at_loss(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        quantity_at_loss = _parse_quantity_at_loss(d.pop("quantityAtLoss", UNSET))

        def _parse_cost_of_quantity_at_loss_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_of_quantity_at_loss_ada = _parse_cost_of_quantity_at_loss_ada(d.pop("costOfQuantityAtLossAda", UNSET))

        def _parse_unrealized_loss_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unrealized_loss_ada = _parse_unrealized_loss_ada(d.pop("unrealizedLossAda", UNSET))

        def _parse_realized_if_sold_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        realized_if_sold_ada = _parse_realized_if_sold_ada(d.pop("realizedIfSoldAda", UNSET))

        def _parse_lots_at_loss(data: object) -> list[MarketDataOpenLot] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lots_at_loss_type_0 = []
                _lots_at_loss_type_0 = data
                for lots_at_loss_type_0_item_data in _lots_at_loss_type_0:
                    lots_at_loss_type_0_item = MarketDataOpenLot.from_dict(lots_at_loss_type_0_item_data)

                    lots_at_loss_type_0.append(lots_at_loss_type_0_item)

                return lots_at_loss_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataOpenLot] | None | Unset, data)

        lots_at_loss = _parse_lots_at_loss(d.pop("lotsAtLoss", UNSET))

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
