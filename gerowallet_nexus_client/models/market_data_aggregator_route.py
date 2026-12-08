from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        best_pool_id (None | str | Unset):
        order_tx_hash (None | str | Unset):
        order_output_index (int | None | Unset):
        dex (MarketDataAggregatorRouteDex | Unset):
        token_in (None | str | Unset):
        token_out (None | str | Unset):
        amount_in (int | None | Unset):
        expected_output (int | None | Unset):
        minimum_output (int | None | Unset):
        stop_loss_output (int | None | Unset):
        price_impact (float | None | Unset):
        lp_fee_percent (float | None | Unset):
        batcher_fee_lovelace (int | None | Unset):
        order_deposit_lovelace (int | None | Unset):
        execution_budget_lovelace (int | None | Unset):
        change_reserve_lovelace (int | None | Unset):
        aggregator_fee_lovelace (int | None | Unset):
        estimated_tx_fee_lovelace (int | None | Unset):
        execution_model (None | str | Unset):
        estimated_settlement (None | str | Unset):
        applied_fee_rate (float | None | Unset):
        verified (bool | None | Unset):
        maximum_input (int | None | Unset):
        requested_amount_in (int | None | Unset):
        partner_fee_lovelace (int | None | Unset):
        partner_payout_address (None | str | Unset):
        queued_orders_ahead (int | None | Unset):
        applied_slippage_percent (float | None | Unset): Slippage in percent that minimumOutput was derived from on a
            forward quote: the request's slippageTolerance (default 0.5), or the wider value chosen for a busy pool when
            autoSlippage is true. Null on exact-out routes.
        auto_slippage (bool | None | Unset): True when the request asked for autoSlippage and the busy-pool advisor
            measured this route's pool (a Minswap V2 pool route, feature enabled), so appliedSlippagePercent may exceed
            slippageTolerance. False on any other forward route. Null on exact-out routes.
        recent_batch_impact_percent (float | None | Unset): Only when the busy-pool advisor measured the pool: the price
            impact in percent that the largest same-direction batch filled on it in the last 5 minutes would have on this
            order (0 on a quiet pool). Null otherwise.
        legs (list[MarketDataAggregatorRouteLeg] | None | Unset): Two-leg routes only: the hops in order. Absent on
            single-pool routes. When present, bestPoolId is null, executionModel is BATCHER_MULTI_HOP, priceImpact and
            lpFeePercent are the compounded route figures, and /build-tx builds one Minswap V2 SwapMultiRouting order when
            the instance enables it, else refuses the route (MULTI_HOP_BUILD_NOT_AVAILABLE).
        intermediate_token (None | str | Unset): Two-leg routes only: the middle asset's unit ('lovelace' for ADA).
            Absent otherwise.
    """

    best_pool_id: None | str | Unset = UNSET
    order_tx_hash: None | str | Unset = UNSET
    order_output_index: int | None | Unset = UNSET
    dex: MarketDataAggregatorRouteDex | Unset = UNSET
    token_in: None | str | Unset = UNSET
    token_out: None | str | Unset = UNSET
    amount_in: int | None | Unset = UNSET
    expected_output: int | None | Unset = UNSET
    minimum_output: int | None | Unset = UNSET
    stop_loss_output: int | None | Unset = UNSET
    price_impact: float | None | Unset = UNSET
    lp_fee_percent: float | None | Unset = UNSET
    batcher_fee_lovelace: int | None | Unset = UNSET
    order_deposit_lovelace: int | None | Unset = UNSET
    execution_budget_lovelace: int | None | Unset = UNSET
    change_reserve_lovelace: int | None | Unset = UNSET
    aggregator_fee_lovelace: int | None | Unset = UNSET
    estimated_tx_fee_lovelace: int | None | Unset = UNSET
    execution_model: None | str | Unset = UNSET
    estimated_settlement: None | str | Unset = UNSET
    applied_fee_rate: float | None | Unset = UNSET
    verified: bool | None | Unset = UNSET
    maximum_input: int | None | Unset = UNSET
    requested_amount_in: int | None | Unset = UNSET
    partner_fee_lovelace: int | None | Unset = UNSET
    partner_payout_address: None | str | Unset = UNSET
    queued_orders_ahead: int | None | Unset = UNSET
    applied_slippage_percent: float | None | Unset = UNSET
    auto_slippage: bool | None | Unset = UNSET
    recent_batch_impact_percent: float | None | Unset = UNSET
    legs: list[MarketDataAggregatorRouteLeg] | None | Unset = UNSET
    intermediate_token: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        best_pool_id: None | str | Unset
        if isinstance(self.best_pool_id, Unset):
            best_pool_id = UNSET
        else:
            best_pool_id = self.best_pool_id

        order_tx_hash: None | str | Unset
        if isinstance(self.order_tx_hash, Unset):
            order_tx_hash = UNSET
        else:
            order_tx_hash = self.order_tx_hash

        order_output_index: int | None | Unset
        if isinstance(self.order_output_index, Unset):
            order_output_index = UNSET
        else:
            order_output_index = self.order_output_index

        dex: str | Unset = UNSET
        if not isinstance(self.dex, Unset):
            dex = self.dex.value

        token_in: None | str | Unset
        if isinstance(self.token_in, Unset):
            token_in = UNSET
        else:
            token_in = self.token_in

        token_out: None | str | Unset
        if isinstance(self.token_out, Unset):
            token_out = UNSET
        else:
            token_out = self.token_out

        amount_in: int | None | Unset
        if isinstance(self.amount_in, Unset):
            amount_in = UNSET
        else:
            amount_in = self.amount_in

        expected_output: int | None | Unset
        if isinstance(self.expected_output, Unset):
            expected_output = UNSET
        else:
            expected_output = self.expected_output

        minimum_output: int | None | Unset
        if isinstance(self.minimum_output, Unset):
            minimum_output = UNSET
        else:
            minimum_output = self.minimum_output

        stop_loss_output: int | None | Unset
        if isinstance(self.stop_loss_output, Unset):
            stop_loss_output = UNSET
        else:
            stop_loss_output = self.stop_loss_output

        price_impact: float | None | Unset
        if isinstance(self.price_impact, Unset):
            price_impact = UNSET
        else:
            price_impact = self.price_impact

        lp_fee_percent: float | None | Unset
        if isinstance(self.lp_fee_percent, Unset):
            lp_fee_percent = UNSET
        else:
            lp_fee_percent = self.lp_fee_percent

        batcher_fee_lovelace: int | None | Unset
        if isinstance(self.batcher_fee_lovelace, Unset):
            batcher_fee_lovelace = UNSET
        else:
            batcher_fee_lovelace = self.batcher_fee_lovelace

        order_deposit_lovelace: int | None | Unset
        if isinstance(self.order_deposit_lovelace, Unset):
            order_deposit_lovelace = UNSET
        else:
            order_deposit_lovelace = self.order_deposit_lovelace

        execution_budget_lovelace: int | None | Unset
        if isinstance(self.execution_budget_lovelace, Unset):
            execution_budget_lovelace = UNSET
        else:
            execution_budget_lovelace = self.execution_budget_lovelace

        change_reserve_lovelace: int | None | Unset
        if isinstance(self.change_reserve_lovelace, Unset):
            change_reserve_lovelace = UNSET
        else:
            change_reserve_lovelace = self.change_reserve_lovelace

        aggregator_fee_lovelace: int | None | Unset
        if isinstance(self.aggregator_fee_lovelace, Unset):
            aggregator_fee_lovelace = UNSET
        else:
            aggregator_fee_lovelace = self.aggregator_fee_lovelace

        estimated_tx_fee_lovelace: int | None | Unset
        if isinstance(self.estimated_tx_fee_lovelace, Unset):
            estimated_tx_fee_lovelace = UNSET
        else:
            estimated_tx_fee_lovelace = self.estimated_tx_fee_lovelace

        execution_model: None | str | Unset
        if isinstance(self.execution_model, Unset):
            execution_model = UNSET
        else:
            execution_model = self.execution_model

        estimated_settlement: None | str | Unset
        if isinstance(self.estimated_settlement, Unset):
            estimated_settlement = UNSET
        else:
            estimated_settlement = self.estimated_settlement

        applied_fee_rate: float | None | Unset
        if isinstance(self.applied_fee_rate, Unset):
            applied_fee_rate = UNSET
        else:
            applied_fee_rate = self.applied_fee_rate

        verified: bool | None | Unset
        if isinstance(self.verified, Unset):
            verified = UNSET
        else:
            verified = self.verified

        maximum_input: int | None | Unset
        if isinstance(self.maximum_input, Unset):
            maximum_input = UNSET
        else:
            maximum_input = self.maximum_input

        requested_amount_in: int | None | Unset
        if isinstance(self.requested_amount_in, Unset):
            requested_amount_in = UNSET
        else:
            requested_amount_in = self.requested_amount_in

        partner_fee_lovelace: int | None | Unset
        if isinstance(self.partner_fee_lovelace, Unset):
            partner_fee_lovelace = UNSET
        else:
            partner_fee_lovelace = self.partner_fee_lovelace

        partner_payout_address: None | str | Unset
        if isinstance(self.partner_payout_address, Unset):
            partner_payout_address = UNSET
        else:
            partner_payout_address = self.partner_payout_address

        queued_orders_ahead: int | None | Unset
        if isinstance(self.queued_orders_ahead, Unset):
            queued_orders_ahead = UNSET
        else:
            queued_orders_ahead = self.queued_orders_ahead

        applied_slippage_percent: float | None | Unset
        if isinstance(self.applied_slippage_percent, Unset):
            applied_slippage_percent = UNSET
        else:
            applied_slippage_percent = self.applied_slippage_percent

        auto_slippage: bool | None | Unset
        if isinstance(self.auto_slippage, Unset):
            auto_slippage = UNSET
        else:
            auto_slippage = self.auto_slippage

        recent_batch_impact_percent: float | None | Unset
        if isinstance(self.recent_batch_impact_percent, Unset):
            recent_batch_impact_percent = UNSET
        else:
            recent_batch_impact_percent = self.recent_batch_impact_percent

        legs: list[dict[str, Any]] | None | Unset
        if isinstance(self.legs, Unset):
            legs = UNSET
        elif isinstance(self.legs, list):
            legs = []
            for legs_type_0_item_data in self.legs:
                legs_type_0_item = legs_type_0_item_data.to_dict()
                legs.append(legs_type_0_item)

        else:
            legs = self.legs

        intermediate_token: None | str | Unset
        if isinstance(self.intermediate_token, Unset):
            intermediate_token = UNSET
        else:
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

        def _parse_best_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        best_pool_id = _parse_best_pool_id(d.pop("bestPoolId", UNSET))

        def _parse_order_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_tx_hash = _parse_order_tx_hash(d.pop("orderTxHash", UNSET))

        def _parse_order_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_output_index = _parse_order_output_index(d.pop("orderOutputIndex", UNSET))

        _dex = d.pop("dex", UNSET)
        dex: MarketDataAggregatorRouteDex | Unset
        if isinstance(_dex, Unset):
            dex = UNSET
        else:
            dex = MarketDataAggregatorRouteDex(_dex)

        def _parse_token_in(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_in = _parse_token_in(d.pop("tokenIn", UNSET))

        def _parse_token_out(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_out = _parse_token_out(d.pop("tokenOut", UNSET))

        def _parse_amount_in(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        amount_in = _parse_amount_in(d.pop("amountIn", UNSET))

        def _parse_expected_output(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expected_output = _parse_expected_output(d.pop("expectedOutput", UNSET))

        def _parse_minimum_output(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        minimum_output = _parse_minimum_output(d.pop("minimumOutput", UNSET))

        def _parse_stop_loss_output(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        stop_loss_output = _parse_stop_loss_output(d.pop("stopLossOutput", UNSET))

        def _parse_price_impact(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_impact = _parse_price_impact(d.pop("priceImpact", UNSET))

        def _parse_lp_fee_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lp_fee_percent = _parse_lp_fee_percent(d.pop("lpFeePercent", UNSET))

        def _parse_batcher_fee_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        batcher_fee_lovelace = _parse_batcher_fee_lovelace(d.pop("batcherFeeLovelace", UNSET))

        def _parse_order_deposit_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_deposit_lovelace = _parse_order_deposit_lovelace(d.pop("orderDepositLovelace", UNSET))

        def _parse_execution_budget_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        execution_budget_lovelace = _parse_execution_budget_lovelace(d.pop("executionBudgetLovelace", UNSET))

        def _parse_change_reserve_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        change_reserve_lovelace = _parse_change_reserve_lovelace(d.pop("changeReserveLovelace", UNSET))

        def _parse_aggregator_fee_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        aggregator_fee_lovelace = _parse_aggregator_fee_lovelace(d.pop("aggregatorFeeLovelace", UNSET))

        def _parse_estimated_tx_fee_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        estimated_tx_fee_lovelace = _parse_estimated_tx_fee_lovelace(d.pop("estimatedTxFeeLovelace", UNSET))

        def _parse_execution_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        execution_model = _parse_execution_model(d.pop("executionModel", UNSET))

        def _parse_estimated_settlement(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimated_settlement = _parse_estimated_settlement(d.pop("estimatedSettlement", UNSET))

        def _parse_applied_fee_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        applied_fee_rate = _parse_applied_fee_rate(d.pop("appliedFeeRate", UNSET))

        def _parse_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        verified = _parse_verified(d.pop("verified", UNSET))

        def _parse_maximum_input(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        maximum_input = _parse_maximum_input(d.pop("maximumInput", UNSET))

        def _parse_requested_amount_in(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        requested_amount_in = _parse_requested_amount_in(d.pop("requestedAmountIn", UNSET))

        def _parse_partner_fee_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        partner_fee_lovelace = _parse_partner_fee_lovelace(d.pop("partnerFeeLovelace", UNSET))

        def _parse_partner_payout_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_payout_address = _parse_partner_payout_address(d.pop("partnerPayoutAddress", UNSET))

        def _parse_queued_orders_ahead(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        queued_orders_ahead = _parse_queued_orders_ahead(d.pop("queuedOrdersAhead", UNSET))

        def _parse_applied_slippage_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        applied_slippage_percent = _parse_applied_slippage_percent(d.pop("appliedSlippagePercent", UNSET))

        def _parse_auto_slippage(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_slippage = _parse_auto_slippage(d.pop("autoSlippage", UNSET))

        def _parse_recent_batch_impact_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recent_batch_impact_percent = _parse_recent_batch_impact_percent(d.pop("recentBatchImpactPercent", UNSET))

        def _parse_legs(data: object) -> list[MarketDataAggregatorRouteLeg] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                legs_type_0 = []
                _legs_type_0 = data
                for legs_type_0_item_data in _legs_type_0:
                    legs_type_0_item = MarketDataAggregatorRouteLeg.from_dict(legs_type_0_item_data)

                    legs_type_0.append(legs_type_0_item)

                return legs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataAggregatorRouteLeg] | None | Unset, data)

        legs = _parse_legs(d.pop("legs", UNSET))

        def _parse_intermediate_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        intermediate_token = _parse_intermediate_token(d.pop("intermediateToken", UNSET))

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
