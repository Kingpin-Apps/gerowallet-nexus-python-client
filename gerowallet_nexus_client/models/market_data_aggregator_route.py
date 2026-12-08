from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_aggregator_route_dex import MarketDataAggregatorRouteDex
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_aggregator_route_leg import MarketDataAggregatorRouteLeg


T = TypeVar("T", bound="MarketDataAggregatorRoute")


@_attrs_define
class MarketDataAggregatorRoute:
    """
    Attributes:
        best_pool_id (str | Unset):
        order_tx_hash (str | Unset):
        order_output_index (int | Unset):
        dex (MarketDataAggregatorRouteDex | Unset):
        token_in (str | Unset):
        token_out (str | Unset):
        amount_in (int | Unset):
        expected_output (int | Unset):
        minimum_output (int | Unset):
        stop_loss_output (int | Unset):
        price_impact (float | Unset):
        lp_fee_percent (float | Unset):
        batcher_fee_lovelace (int | Unset):
        order_deposit_lovelace (int | Unset):
        execution_budget_lovelace (int | Unset):
        change_reserve_lovelace (int | Unset):
        aggregator_fee_lovelace (int | Unset):
        estimated_tx_fee_lovelace (int | Unset):
        execution_model (str | Unset):
        estimated_settlement (str | Unset):
        applied_fee_rate (float | Unset):
        verified (bool | Unset):
        maximum_input (int | Unset):
        requested_amount_in (int | Unset):
        partner_fee_lovelace (int | Unset):
        partner_payout_address (str | Unset):
        queued_orders_ahead (int | Unset):
        applied_slippage_percent (float | Unset): Slippage in percent that minimumOutput was derived from on a forward
            quote: the request's slippageTolerance (default 0.5), or the wider value chosen for a busy pool when
            autoSlippage is true. Null on exact-out routes.
        auto_slippage (bool | Unset): True when the request asked for autoSlippage and the busy-pool advisor measured
            this route's pool (a Minswap V2 pool route, feature enabled), so appliedSlippagePercent may exceed
            slippageTolerance. False on any other forward route. Null on exact-out routes.
        recent_batch_impact_percent (float | Unset): Only when the busy-pool advisor measured the pool: the price impact
            in percent that the largest same-direction batch filled on it in the last 5 minutes would have on this order (0
            on a quiet pool). Null otherwise.
        legs (list[MarketDataAggregatorRouteLeg] | Unset): Two-leg routes only: the hops in order. Absent on single-pool
            routes. When present, bestPoolId is null, executionModel is BATCHER_MULTI_HOP, priceImpact and lpFeePercent are
            the compounded route figures, and /build-tx builds one Minswap V2 SwapMultiRouting order when the instance
            enables it, else refuses the route (MULTI_HOP_BUILD_NOT_AVAILABLE).
        intermediate_token (str | Unset): Two-leg routes only: the middle asset's unit ('lovelace' for ADA). Absent
            otherwise.
    """

    best_pool_id: str | Unset = UNSET
    order_tx_hash: str | Unset = UNSET
    order_output_index: int | Unset = UNSET
    dex: MarketDataAggregatorRouteDex | Unset = UNSET
    token_in: str | Unset = UNSET
    token_out: str | Unset = UNSET
    amount_in: int | Unset = UNSET
    expected_output: int | Unset = UNSET
    minimum_output: int | Unset = UNSET
    stop_loss_output: int | Unset = UNSET
    price_impact: float | Unset = UNSET
    lp_fee_percent: float | Unset = UNSET
    batcher_fee_lovelace: int | Unset = UNSET
    order_deposit_lovelace: int | Unset = UNSET
    execution_budget_lovelace: int | Unset = UNSET
    change_reserve_lovelace: int | Unset = UNSET
    aggregator_fee_lovelace: int | Unset = UNSET
    estimated_tx_fee_lovelace: int | Unset = UNSET
    execution_model: str | Unset = UNSET
    estimated_settlement: str | Unset = UNSET
    applied_fee_rate: float | Unset = UNSET
    verified: bool | Unset = UNSET
    maximum_input: int | Unset = UNSET
    requested_amount_in: int | Unset = UNSET
    partner_fee_lovelace: int | Unset = UNSET
    partner_payout_address: str | Unset = UNSET
    queued_orders_ahead: int | Unset = UNSET
    applied_slippage_percent: float | Unset = UNSET
    auto_slippage: bool | Unset = UNSET
    recent_batch_impact_percent: float | Unset = UNSET
    legs: list[MarketDataAggregatorRouteLeg] | Unset = UNSET
    intermediate_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        best_pool_id = self.best_pool_id

        order_tx_hash = self.order_tx_hash

        order_output_index = self.order_output_index

        dex: str | Unset = UNSET
        if not isinstance(self.dex, Unset):
            dex = self.dex.value

        token_in = self.token_in

        token_out = self.token_out

        amount_in = self.amount_in

        expected_output = self.expected_output

        minimum_output = self.minimum_output

        stop_loss_output = self.stop_loss_output

        price_impact = self.price_impact

        lp_fee_percent = self.lp_fee_percent

        batcher_fee_lovelace = self.batcher_fee_lovelace

        order_deposit_lovelace = self.order_deposit_lovelace

        execution_budget_lovelace = self.execution_budget_lovelace

        change_reserve_lovelace = self.change_reserve_lovelace

        aggregator_fee_lovelace = self.aggregator_fee_lovelace

        estimated_tx_fee_lovelace = self.estimated_tx_fee_lovelace

        execution_model = self.execution_model

        estimated_settlement = self.estimated_settlement

        applied_fee_rate = self.applied_fee_rate

        verified = self.verified

        maximum_input = self.maximum_input

        requested_amount_in = self.requested_amount_in

        partner_fee_lovelace = self.partner_fee_lovelace

        partner_payout_address = self.partner_payout_address

        queued_orders_ahead = self.queued_orders_ahead

        applied_slippage_percent = self.applied_slippage_percent

        auto_slippage = self.auto_slippage

        recent_batch_impact_percent = self.recent_batch_impact_percent

        legs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.legs, Unset):
            legs = []
            for legs_item_data in self.legs:
                legs_item = legs_item_data.to_dict()
                legs.append(legs_item)

        intermediate_token = self.intermediate_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if best_pool_id is not UNSET:
            field_dict["bestPoolId"] = best_pool_id
        if order_tx_hash is not UNSET:
            field_dict["orderTxHash"] = order_tx_hash
        if order_output_index is not UNSET:
            field_dict["orderOutputIndex"] = order_output_index
        if dex is not UNSET:
            field_dict["dex"] = dex
        if token_in is not UNSET:
            field_dict["tokenIn"] = token_in
        if token_out is not UNSET:
            field_dict["tokenOut"] = token_out
        if amount_in is not UNSET:
            field_dict["amountIn"] = amount_in
        if expected_output is not UNSET:
            field_dict["expectedOutput"] = expected_output
        if minimum_output is not UNSET:
            field_dict["minimumOutput"] = minimum_output
        if stop_loss_output is not UNSET:
            field_dict["stopLossOutput"] = stop_loss_output
        if price_impact is not UNSET:
            field_dict["priceImpact"] = price_impact
        if lp_fee_percent is not UNSET:
            field_dict["lpFeePercent"] = lp_fee_percent
        if batcher_fee_lovelace is not UNSET:
            field_dict["batcherFeeLovelace"] = batcher_fee_lovelace
        if order_deposit_lovelace is not UNSET:
            field_dict["orderDepositLovelace"] = order_deposit_lovelace
        if execution_budget_lovelace is not UNSET:
            field_dict["executionBudgetLovelace"] = execution_budget_lovelace
        if change_reserve_lovelace is not UNSET:
            field_dict["changeReserveLovelace"] = change_reserve_lovelace
        if aggregator_fee_lovelace is not UNSET:
            field_dict["aggregatorFeeLovelace"] = aggregator_fee_lovelace
        if estimated_tx_fee_lovelace is not UNSET:
            field_dict["estimatedTxFeeLovelace"] = estimated_tx_fee_lovelace
        if execution_model is not UNSET:
            field_dict["executionModel"] = execution_model
        if estimated_settlement is not UNSET:
            field_dict["estimatedSettlement"] = estimated_settlement
        if applied_fee_rate is not UNSET:
            field_dict["appliedFeeRate"] = applied_fee_rate
        if verified is not UNSET:
            field_dict["verified"] = verified
        if maximum_input is not UNSET:
            field_dict["maximumInput"] = maximum_input
        if requested_amount_in is not UNSET:
            field_dict["requestedAmountIn"] = requested_amount_in
        if partner_fee_lovelace is not UNSET:
            field_dict["partnerFeeLovelace"] = partner_fee_lovelace
        if partner_payout_address is not UNSET:
            field_dict["partnerPayoutAddress"] = partner_payout_address
        if queued_orders_ahead is not UNSET:
            field_dict["queuedOrdersAhead"] = queued_orders_ahead
        if applied_slippage_percent is not UNSET:
            field_dict["appliedSlippagePercent"] = applied_slippage_percent
        if auto_slippage is not UNSET:
            field_dict["autoSlippage"] = auto_slippage
        if recent_batch_impact_percent is not UNSET:
            field_dict["recentBatchImpactPercent"] = recent_batch_impact_percent
        if legs is not UNSET:
            field_dict["legs"] = legs
        if intermediate_token is not UNSET:
            field_dict["intermediateToken"] = intermediate_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_aggregator_route_leg import MarketDataAggregatorRouteLeg

        d = dict(src_dict)
        best_pool_id = d.pop("bestPoolId", UNSET)

        order_tx_hash = d.pop("orderTxHash", UNSET)

        order_output_index = d.pop("orderOutputIndex", UNSET)

        _dex = d.pop("dex", UNSET)
        dex: MarketDataAggregatorRouteDex | Unset
        if isinstance(_dex, Unset):
            dex = UNSET
        else:
            dex = MarketDataAggregatorRouteDex(_dex)

        token_in = d.pop("tokenIn", UNSET)

        token_out = d.pop("tokenOut", UNSET)

        amount_in = d.pop("amountIn", UNSET)

        expected_output = d.pop("expectedOutput", UNSET)

        minimum_output = d.pop("minimumOutput", UNSET)

        stop_loss_output = d.pop("stopLossOutput", UNSET)

        price_impact = d.pop("priceImpact", UNSET)

        lp_fee_percent = d.pop("lpFeePercent", UNSET)

        batcher_fee_lovelace = d.pop("batcherFeeLovelace", UNSET)

        order_deposit_lovelace = d.pop("orderDepositLovelace", UNSET)

        execution_budget_lovelace = d.pop("executionBudgetLovelace", UNSET)

        change_reserve_lovelace = d.pop("changeReserveLovelace", UNSET)

        aggregator_fee_lovelace = d.pop("aggregatorFeeLovelace", UNSET)

        estimated_tx_fee_lovelace = d.pop("estimatedTxFeeLovelace", UNSET)

        execution_model = d.pop("executionModel", UNSET)

        estimated_settlement = d.pop("estimatedSettlement", UNSET)

        applied_fee_rate = d.pop("appliedFeeRate", UNSET)

        verified = d.pop("verified", UNSET)

        maximum_input = d.pop("maximumInput", UNSET)

        requested_amount_in = d.pop("requestedAmountIn", UNSET)

        partner_fee_lovelace = d.pop("partnerFeeLovelace", UNSET)

        partner_payout_address = d.pop("partnerPayoutAddress", UNSET)

        queued_orders_ahead = d.pop("queuedOrdersAhead", UNSET)

        applied_slippage_percent = d.pop("appliedSlippagePercent", UNSET)

        auto_slippage = d.pop("autoSlippage", UNSET)

        recent_batch_impact_percent = d.pop("recentBatchImpactPercent", UNSET)

        _legs = d.pop("legs", UNSET)
        legs: list[MarketDataAggregatorRouteLeg] | Unset = UNSET
        if _legs is not UNSET:
            legs = []
            for legs_item_data in _legs:
                legs_item = MarketDataAggregatorRouteLeg.from_dict(legs_item_data)

                legs.append(legs_item)

        intermediate_token = d.pop("intermediateToken", UNSET)

        market_data_aggregator_route = cls(
            best_pool_id=best_pool_id,
            order_tx_hash=order_tx_hash,
            order_output_index=order_output_index,
            dex=dex,
            token_in=token_in,
            token_out=token_out,
            amount_in=amount_in,
            expected_output=expected_output,
            minimum_output=minimum_output,
            stop_loss_output=stop_loss_output,
            price_impact=price_impact,
            lp_fee_percent=lp_fee_percent,
            batcher_fee_lovelace=batcher_fee_lovelace,
            order_deposit_lovelace=order_deposit_lovelace,
            execution_budget_lovelace=execution_budget_lovelace,
            change_reserve_lovelace=change_reserve_lovelace,
            aggregator_fee_lovelace=aggregator_fee_lovelace,
            estimated_tx_fee_lovelace=estimated_tx_fee_lovelace,
            execution_model=execution_model,
            estimated_settlement=estimated_settlement,
            applied_fee_rate=applied_fee_rate,
            verified=verified,
            maximum_input=maximum_input,
            requested_amount_in=requested_amount_in,
            partner_fee_lovelace=partner_fee_lovelace,
            partner_payout_address=partner_payout_address,
            queued_orders_ahead=queued_orders_ahead,
            applied_slippage_percent=applied_slippage_percent,
            auto_slippage=auto_slippage,
            recent_batch_impact_percent=recent_batch_impact_percent,
            legs=legs,
            intermediate_token=intermediate_token,
        )

        market_data_aggregator_route.additional_properties = d
        return market_data_aggregator_route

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
