from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_route_policy import MarketDataRoutePolicy


T = TypeVar("T", bound="MarketDataAggregatorQuoteRequest")


@_attrs_define
class MarketDataAggregatorQuoteRequest:
    """
    Attributes:
        token_in (str | Unset):
        token_out (str | Unset):
        amount_in (str | Unset):
        slippage_tolerance (float | Unset):
        auto_slippage (bool | Unset): Opt in to busy-pool slippage. When true, a Minswap V2 route's floor is
            slippageTolerance plus the price impact the largest same-direction batch filled on the pool in the last 5
            minutes would have on this order, capped at 5% (both are server defaults). A quiet pool keeps slippageTolerance,
            as does every other DEX. Another buyer's order can reach the batcher while the user signs and move the pool past
            a tight floor, which kills the order and costs the upfront fees; this widens the floor only where that has just
            happened. Each route reports what was applied in appliedSlippagePercent, autoSlippage and
            recentBatchImpactPercent. Null or false uses slippageTolerance as is. Ignored by /reverse-quote. Example: True.
        max_hops (int | Unset):
        allow_split (bool | Unset):
        allow_unverified (bool | Unset):
        exclude_dexes (list[str] | Unset):
        sender_address (str | Unset):
        partner_payout_address (str | Unset):
        partner_fee_bps (int | Unset):
        partner_api_key_id (str | Unset):
        partner_fee_fixed_lovelace (int | Unset):
        partner_max_fee_lovelace (int | Unset):
        gero_fee_bps (int | Unset):
        gero_fee_fixed_lovelace (int | Unset):
        gero_fee_fixed_small_lovelace (int | Unset):
        partner_fee_fixed_small_lovelace (int | Unset):
        fee_tier_threshold_lovelace (int | Unset):
        route_policy (MarketDataRoutePolicy | Unset):
    """

    token_in: str | Unset = UNSET
    token_out: str | Unset = UNSET
    amount_in: str | Unset = UNSET
    slippage_tolerance: float | Unset = UNSET
    auto_slippage: bool | Unset = UNSET
    max_hops: int | Unset = UNSET
    allow_split: bool | Unset = UNSET
    allow_unverified: bool | Unset = UNSET
    exclude_dexes: list[str] | Unset = UNSET
    sender_address: str | Unset = UNSET
    partner_payout_address: str | Unset = UNSET
    partner_fee_bps: int | Unset = UNSET
    partner_api_key_id: str | Unset = UNSET
    partner_fee_fixed_lovelace: int | Unset = UNSET
    partner_max_fee_lovelace: int | Unset = UNSET
    gero_fee_bps: int | Unset = UNSET
    gero_fee_fixed_lovelace: int | Unset = UNSET
    gero_fee_fixed_small_lovelace: int | Unset = UNSET
    partner_fee_fixed_small_lovelace: int | Unset = UNSET
    fee_tier_threshold_lovelace: int | Unset = UNSET
    route_policy: MarketDataRoutePolicy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_in = self.token_in

        token_out = self.token_out

        amount_in = self.amount_in

        slippage_tolerance = self.slippage_tolerance

        auto_slippage = self.auto_slippage

        max_hops = self.max_hops

        allow_split = self.allow_split

        allow_unverified = self.allow_unverified

        exclude_dexes: list[str] | Unset = UNSET
        if not isinstance(self.exclude_dexes, Unset):
            exclude_dexes = self.exclude_dexes

        sender_address = self.sender_address

        partner_payout_address = self.partner_payout_address

        partner_fee_bps = self.partner_fee_bps

        partner_api_key_id = self.partner_api_key_id

        partner_fee_fixed_lovelace = self.partner_fee_fixed_lovelace

        partner_max_fee_lovelace = self.partner_max_fee_lovelace

        gero_fee_bps = self.gero_fee_bps

        gero_fee_fixed_lovelace = self.gero_fee_fixed_lovelace

        gero_fee_fixed_small_lovelace = self.gero_fee_fixed_small_lovelace

        partner_fee_fixed_small_lovelace = self.partner_fee_fixed_small_lovelace

        fee_tier_threshold_lovelace = self.fee_tier_threshold_lovelace

        route_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.route_policy, Unset):
            route_policy = self.route_policy.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if token_in is not UNSET:
            field_dict["tokenIn"] = token_in
        if token_out is not UNSET:
            field_dict["tokenOut"] = token_out
        if amount_in is not UNSET:
            field_dict["amountIn"] = amount_in
        if slippage_tolerance is not UNSET:
            field_dict["slippageTolerance"] = slippage_tolerance
        if auto_slippage is not UNSET:
            field_dict["autoSlippage"] = auto_slippage
        if max_hops is not UNSET:
            field_dict["maxHops"] = max_hops
        if allow_split is not UNSET:
            field_dict["allowSplit"] = allow_split
        if allow_unverified is not UNSET:
            field_dict["allowUnverified"] = allow_unverified
        if exclude_dexes is not UNSET:
            field_dict["excludeDexes"] = exclude_dexes
        if sender_address is not UNSET:
            field_dict["senderAddress"] = sender_address
        if partner_payout_address is not UNSET:
            field_dict["partnerPayoutAddress"] = partner_payout_address
        if partner_fee_bps is not UNSET:
            field_dict["partnerFeeBps"] = partner_fee_bps
        if partner_api_key_id is not UNSET:
            field_dict["partnerApiKeyId"] = partner_api_key_id
        if partner_fee_fixed_lovelace is not UNSET:
            field_dict["partnerFeeFixedLovelace"] = partner_fee_fixed_lovelace
        if partner_max_fee_lovelace is not UNSET:
            field_dict["partnerMaxFeeLovelace"] = partner_max_fee_lovelace
        if gero_fee_bps is not UNSET:
            field_dict["geroFeeBps"] = gero_fee_bps
        if gero_fee_fixed_lovelace is not UNSET:
            field_dict["geroFeeFixedLovelace"] = gero_fee_fixed_lovelace
        if gero_fee_fixed_small_lovelace is not UNSET:
            field_dict["geroFeeFixedSmallLovelace"] = gero_fee_fixed_small_lovelace
        if partner_fee_fixed_small_lovelace is not UNSET:
            field_dict["partnerFeeFixedSmallLovelace"] = partner_fee_fixed_small_lovelace
        if fee_tier_threshold_lovelace is not UNSET:
            field_dict["feeTierThresholdLovelace"] = fee_tier_threshold_lovelace
        if route_policy is not UNSET:
            field_dict["routePolicy"] = route_policy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_route_policy import MarketDataRoutePolicy

        d = dict(src_dict)
        token_in = d.pop("tokenIn", UNSET)

        token_out = d.pop("tokenOut", UNSET)

        amount_in = d.pop("amountIn", UNSET)

        slippage_tolerance = d.pop("slippageTolerance", UNSET)

        auto_slippage = d.pop("autoSlippage", UNSET)

        max_hops = d.pop("maxHops", UNSET)

        allow_split = d.pop("allowSplit", UNSET)

        allow_unverified = d.pop("allowUnverified", UNSET)

        exclude_dexes = cast(list[str], d.pop("excludeDexes", UNSET))

        sender_address = d.pop("senderAddress", UNSET)

        partner_payout_address = d.pop("partnerPayoutAddress", UNSET)

        partner_fee_bps = d.pop("partnerFeeBps", UNSET)

        partner_api_key_id = d.pop("partnerApiKeyId", UNSET)

        partner_fee_fixed_lovelace = d.pop("partnerFeeFixedLovelace", UNSET)

        partner_max_fee_lovelace = d.pop("partnerMaxFeeLovelace", UNSET)

        gero_fee_bps = d.pop("geroFeeBps", UNSET)

        gero_fee_fixed_lovelace = d.pop("geroFeeFixedLovelace", UNSET)

        gero_fee_fixed_small_lovelace = d.pop("geroFeeFixedSmallLovelace", UNSET)

        partner_fee_fixed_small_lovelace = d.pop("partnerFeeFixedSmallLovelace", UNSET)

        fee_tier_threshold_lovelace = d.pop("feeTierThresholdLovelace", UNSET)

        _route_policy = d.pop("routePolicy", UNSET)
        route_policy: MarketDataRoutePolicy | Unset
        if isinstance(_route_policy, Unset):
            route_policy = UNSET
        else:
            route_policy = MarketDataRoutePolicy.from_dict(_route_policy)

        market_data_aggregator_quote_request = cls(
            token_in=token_in,
            token_out=token_out,
            amount_in=amount_in,
            slippage_tolerance=slippage_tolerance,
            auto_slippage=auto_slippage,
            max_hops=max_hops,
            allow_split=allow_split,
            allow_unverified=allow_unverified,
            exclude_dexes=exclude_dexes,
            sender_address=sender_address,
            partner_payout_address=partner_payout_address,
            partner_fee_bps=partner_fee_bps,
            partner_api_key_id=partner_api_key_id,
            partner_fee_fixed_lovelace=partner_fee_fixed_lovelace,
            partner_max_fee_lovelace=partner_max_fee_lovelace,
            gero_fee_bps=gero_fee_bps,
            gero_fee_fixed_lovelace=gero_fee_fixed_lovelace,
            gero_fee_fixed_small_lovelace=gero_fee_fixed_small_lovelace,
            partner_fee_fixed_small_lovelace=partner_fee_fixed_small_lovelace,
            fee_tier_threshold_lovelace=fee_tier_threshold_lovelace,
            route_policy=route_policy,
        )

        market_data_aggregator_quote_request.additional_properties = d
        return market_data_aggregator_quote_request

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
