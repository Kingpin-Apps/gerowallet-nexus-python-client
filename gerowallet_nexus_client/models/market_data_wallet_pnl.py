from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataWalletPnl")


@_attrs_define
class MarketDataWalletPnl:
    """
    Attributes:
        unit (None | str | Unset):
        display_name (None | str | Unset):
        current_quantity (float | None | Unset): The wallet's live balance of the token, in display units (decimals
            applied).
        avg_cost_basis_ada (float | None | Unset): Average ADA cost per token of the bought lots the wallet still holds,
            after earlier sales took lots by the requested costBasisMethod (oldest first under AVERAGE). Null when nothing
            held was bought: the holding came in by transfer, airdrop or reward, or every bought lot has been sold.
        current_price_ada (float | None | Unset):
        realized_pnl_ada (float | None | Unset):
        unrealized_pnl_ada (float | None | Unset):
        total_pnl_ada (float | None | Unset):
        unknown_cost_quantity (float | None | Unset): Held quantity whose acquisition predates the indexed history. Null
            when there is none, which is the normal case now that every wallet's full history is fetched.
        swap_acquired_quantity (float | None | Unset): Total quantity ever bought with a known ADA cost, sold lots
            included.
        received_quantity (float | None | Unset): Total quantity ever received without a buy (transfers in, airdrops,
            rewards, loan collateral coming back), counted at zero cost. Not reduced by sales or transfers out.
        zero_cost_quantity (float | None | Unset): How much of currentQuantity is held at zero cost: received by
            transfer, airdrop or reward rather than bought, or not traceable to a buy. Its whole value counts as profit, so
            a token moved in from the user's own other wallet shows inflated P&L; ask for both wallets in one multi-wallet
            P&L call to net such transfers out. Null when every held unit was bought. May count slightly too much, never too
            little.
        total_sold_quantity (float | None | Unset):
        total_sold_ada (float | None | Unset):
        avg_sell_price_ada (float | None | Unset):
        cost_basis_complete (bool | None | Unset): False only when part of the holding predates the indexed history
            (unknownCostQuantity). Zero-cost holdings do not make it false; check zeroCostQuantity for those.
    """

    unit: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    current_quantity: float | None | Unset = UNSET
    avg_cost_basis_ada: float | None | Unset = UNSET
    current_price_ada: float | None | Unset = UNSET
    realized_pnl_ada: float | None | Unset = UNSET
    unrealized_pnl_ada: float | None | Unset = UNSET
    total_pnl_ada: float | None | Unset = UNSET
    unknown_cost_quantity: float | None | Unset = UNSET
    swap_acquired_quantity: float | None | Unset = UNSET
    received_quantity: float | None | Unset = UNSET
    zero_cost_quantity: float | None | Unset = UNSET
    total_sold_quantity: float | None | Unset = UNSET
    total_sold_ada: float | None | Unset = UNSET
    avg_sell_price_ada: float | None | Unset = UNSET
    cost_basis_complete: bool | None | Unset = UNSET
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

        current_quantity: float | None | Unset
        if isinstance(self.current_quantity, Unset):
            current_quantity = UNSET
        else:
            current_quantity = self.current_quantity

        avg_cost_basis_ada: float | None | Unset
        if isinstance(self.avg_cost_basis_ada, Unset):
            avg_cost_basis_ada = UNSET
        else:
            avg_cost_basis_ada = self.avg_cost_basis_ada

        current_price_ada: float | None | Unset
        if isinstance(self.current_price_ada, Unset):
            current_price_ada = UNSET
        else:
            current_price_ada = self.current_price_ada

        realized_pnl_ada: float | None | Unset
        if isinstance(self.realized_pnl_ada, Unset):
            realized_pnl_ada = UNSET
        else:
            realized_pnl_ada = self.realized_pnl_ada

        unrealized_pnl_ada: float | None | Unset
        if isinstance(self.unrealized_pnl_ada, Unset):
            unrealized_pnl_ada = UNSET
        else:
            unrealized_pnl_ada = self.unrealized_pnl_ada

        total_pnl_ada: float | None | Unset
        if isinstance(self.total_pnl_ada, Unset):
            total_pnl_ada = UNSET
        else:
            total_pnl_ada = self.total_pnl_ada

        unknown_cost_quantity: float | None | Unset
        if isinstance(self.unknown_cost_quantity, Unset):
            unknown_cost_quantity = UNSET
        else:
            unknown_cost_quantity = self.unknown_cost_quantity

        swap_acquired_quantity: float | None | Unset
        if isinstance(self.swap_acquired_quantity, Unset):
            swap_acquired_quantity = UNSET
        else:
            swap_acquired_quantity = self.swap_acquired_quantity

        received_quantity: float | None | Unset
        if isinstance(self.received_quantity, Unset):
            received_quantity = UNSET
        else:
            received_quantity = self.received_quantity

        zero_cost_quantity: float | None | Unset
        if isinstance(self.zero_cost_quantity, Unset):
            zero_cost_quantity = UNSET
        else:
            zero_cost_quantity = self.zero_cost_quantity

        total_sold_quantity: float | None | Unset
        if isinstance(self.total_sold_quantity, Unset):
            total_sold_quantity = UNSET
        else:
            total_sold_quantity = self.total_sold_quantity

        total_sold_ada: float | None | Unset
        if isinstance(self.total_sold_ada, Unset):
            total_sold_ada = UNSET
        else:
            total_sold_ada = self.total_sold_ada

        avg_sell_price_ada: float | None | Unset
        if isinstance(self.avg_sell_price_ada, Unset):
            avg_sell_price_ada = UNSET
        else:
            avg_sell_price_ada = self.avg_sell_price_ada

        cost_basis_complete: bool | None | Unset
        if isinstance(self.cost_basis_complete, Unset):
            cost_basis_complete = UNSET
        else:
            cost_basis_complete = self.cost_basis_complete

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unit is not UNSET:
            field_dict["unit"] = unit
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if current_quantity is not UNSET:
            field_dict["currentQuantity"] = current_quantity
        if avg_cost_basis_ada is not UNSET:
            field_dict["avgCostBasisAda"] = avg_cost_basis_ada
        if current_price_ada is not UNSET:
            field_dict["currentPriceAda"] = current_price_ada
        if realized_pnl_ada is not UNSET:
            field_dict["realizedPnlAda"] = realized_pnl_ada
        if unrealized_pnl_ada is not UNSET:
            field_dict["unrealizedPnlAda"] = unrealized_pnl_ada
        if total_pnl_ada is not UNSET:
            field_dict["totalPnlAda"] = total_pnl_ada
        if unknown_cost_quantity is not UNSET:
            field_dict["unknownCostQuantity"] = unknown_cost_quantity
        if swap_acquired_quantity is not UNSET:
            field_dict["swapAcquiredQuantity"] = swap_acquired_quantity
        if received_quantity is not UNSET:
            field_dict["receivedQuantity"] = received_quantity
        if zero_cost_quantity is not UNSET:
            field_dict["zeroCostQuantity"] = zero_cost_quantity
        if total_sold_quantity is not UNSET:
            field_dict["totalSoldQuantity"] = total_sold_quantity
        if total_sold_ada is not UNSET:
            field_dict["totalSoldAda"] = total_sold_ada
        if avg_sell_price_ada is not UNSET:
            field_dict["avgSellPriceAda"] = avg_sell_price_ada
        if cost_basis_complete is not UNSET:
            field_dict["costBasisComplete"] = cost_basis_complete

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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

        def _parse_current_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_quantity = _parse_current_quantity(d.pop("currentQuantity", UNSET))

        def _parse_avg_cost_basis_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_cost_basis_ada = _parse_avg_cost_basis_ada(d.pop("avgCostBasisAda", UNSET))

        def _parse_current_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_price_ada = _parse_current_price_ada(d.pop("currentPriceAda", UNSET))

        def _parse_realized_pnl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        realized_pnl_ada = _parse_realized_pnl_ada(d.pop("realizedPnlAda", UNSET))

        def _parse_unrealized_pnl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unrealized_pnl_ada = _parse_unrealized_pnl_ada(d.pop("unrealizedPnlAda", UNSET))

        def _parse_total_pnl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_pnl_ada = _parse_total_pnl_ada(d.pop("totalPnlAda", UNSET))

        def _parse_unknown_cost_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unknown_cost_quantity = _parse_unknown_cost_quantity(d.pop("unknownCostQuantity", UNSET))

        def _parse_swap_acquired_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        swap_acquired_quantity = _parse_swap_acquired_quantity(d.pop("swapAcquiredQuantity", UNSET))

        def _parse_received_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        received_quantity = _parse_received_quantity(d.pop("receivedQuantity", UNSET))

        def _parse_zero_cost_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        zero_cost_quantity = _parse_zero_cost_quantity(d.pop("zeroCostQuantity", UNSET))

        def _parse_total_sold_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_sold_quantity = _parse_total_sold_quantity(d.pop("totalSoldQuantity", UNSET))

        def _parse_total_sold_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_sold_ada = _parse_total_sold_ada(d.pop("totalSoldAda", UNSET))

        def _parse_avg_sell_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_sell_price_ada = _parse_avg_sell_price_ada(d.pop("avgSellPriceAda", UNSET))

        def _parse_cost_basis_complete(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        cost_basis_complete = _parse_cost_basis_complete(d.pop("costBasisComplete", UNSET))

        market_data_wallet_pnl = cls(
            unit=unit,
            display_name=display_name,
            current_quantity=current_quantity,
            avg_cost_basis_ada=avg_cost_basis_ada,
            current_price_ada=current_price_ada,
            realized_pnl_ada=realized_pnl_ada,
            unrealized_pnl_ada=unrealized_pnl_ada,
            total_pnl_ada=total_pnl_ada,
            unknown_cost_quantity=unknown_cost_quantity,
            swap_acquired_quantity=swap_acquired_quantity,
            received_quantity=received_quantity,
            zero_cost_quantity=zero_cost_quantity,
            total_sold_quantity=total_sold_quantity,
            total_sold_ada=total_sold_ada,
            avg_sell_price_ada=avg_sell_price_ada,
            cost_basis_complete=cost_basis_complete,
        )

        market_data_wallet_pnl.additional_properties = d
        return market_data_wallet_pnl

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
