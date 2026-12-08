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
        token_in (None | str | Unset):
        token_out (None | str | Unset):
        amount_in (None | str | Unset):
        slippage_tolerance (float | None | Unset):
        auto_slippage (bool | None | Unset): Opt in to busy-pool slippage. When true, a Minswap V2 route's floor is
            slippageTolerance plus the price impact the largest same-direction batch filled on the pool in the last 5
            minutes would have on this order, capped at 5% (both are server defaults). A quiet pool keeps slippageTolerance,
            as does every other DEX. Another buyer's order can reach the batcher while the user signs and move the pool past
            a tight floor, which kills the order and costs the upfront fees; this widens the floor only where that has just
            happened. Each route reports what was applied in appliedSlippagePercent, autoSlippage and
            recentBatchImpactPercent. Null or false uses slippageTolerance as is. Ignored by /reverse-quote. Example: True.
        max_hops (int | None | Unset):
        allow_split (bool | None | Unset):
        allow_unverified (bool | None | Unset):
        exclude_dexes (list[str] | None | Unset):
        sender_address (None | str | Unset):
        partner_payout_address (None | str | Unset):
        partner_fee_bps (int | None | Unset):
        partner_api_key_id (None | str | Unset):
        partner_fee_fixed_lovelace (int | None | Unset):
        partner_max_fee_lovelace (int | None | Unset):
        gero_fee_bps (int | None | Unset):
        gero_fee_fixed_lovelace (int | None | Unset):
        gero_fee_fixed_small_lovelace (int | None | Unset):
        partner_fee_fixed_small_lovelace (int | None | Unset):
        fee_tier_threshold_lovelace (int | None | Unset):
        route_policy (MarketDataRoutePolicy | None | Unset):
    """

    token_in: None | str | Unset = UNSET
    token_out: None | str | Unset = UNSET
    amount_in: None | str | Unset = UNSET
    slippage_tolerance: float | None | Unset = UNSET
    auto_slippage: bool | None | Unset = UNSET
    max_hops: int | None | Unset = UNSET
    allow_split: bool | None | Unset = UNSET
    allow_unverified: bool | None | Unset = UNSET
    exclude_dexes: list[str] | None | Unset = UNSET
    sender_address: None | str | Unset = UNSET
    partner_payout_address: None | str | Unset = UNSET
    partner_fee_bps: int | None | Unset = UNSET
    partner_api_key_id: None | str | Unset = UNSET
    partner_fee_fixed_lovelace: int | None | Unset = UNSET
    partner_max_fee_lovelace: int | None | Unset = UNSET
    gero_fee_bps: int | None | Unset = UNSET
    gero_fee_fixed_lovelace: int | None | Unset = UNSET
    gero_fee_fixed_small_lovelace: int | None | Unset = UNSET
    partner_fee_fixed_small_lovelace: int | None | Unset = UNSET
    fee_tier_threshold_lovelace: int | None | Unset = UNSET
    route_policy: MarketDataRoutePolicy | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_route_policy import MarketDataRoutePolicy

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

        amount_in: None | str | Unset
        if isinstance(self.amount_in, Unset):
            amount_in = UNSET
        else:
            amount_in = self.amount_in

        slippage_tolerance: float | None | Unset
        if isinstance(self.slippage_tolerance, Unset):
            slippage_tolerance = UNSET
        else:
            slippage_tolerance = self.slippage_tolerance

        auto_slippage: bool | None | Unset
        if isinstance(self.auto_slippage, Unset):
            auto_slippage = UNSET
        else:
            auto_slippage = self.auto_slippage

        max_hops: int | None | Unset
        if isinstance(self.max_hops, Unset):
            max_hops = UNSET
        else:
            max_hops = self.max_hops

        allow_split: bool | None | Unset
        if isinstance(self.allow_split, Unset):
            allow_split = UNSET
        else:
            allow_split = self.allow_split

        allow_unverified: bool | None | Unset
        if isinstance(self.allow_unverified, Unset):
            allow_unverified = UNSET
        else:
            allow_unverified = self.allow_unverified

        exclude_dexes: list[str] | None | Unset
        if isinstance(self.exclude_dexes, Unset):
            exclude_dexes = UNSET
        elif isinstance(self.exclude_dexes, list):
            exclude_dexes = self.exclude_dexes

        else:
            exclude_dexes = self.exclude_dexes

        sender_address: None | str | Unset
        if isinstance(self.sender_address, Unset):
            sender_address = UNSET
        else:
            sender_address = self.sender_address

        partner_payout_address: None | str | Unset
        if isinstance(self.partner_payout_address, Unset):
            partner_payout_address = UNSET
        else:
            partner_payout_address = self.partner_payout_address

        partner_fee_bps: int | None | Unset
        if isinstance(self.partner_fee_bps, Unset):
            partner_fee_bps = UNSET
        else:
            partner_fee_bps = self.partner_fee_bps

        partner_api_key_id: None | str | Unset
        if isinstance(self.partner_api_key_id, Unset):
            partner_api_key_id = UNSET
        else:
            partner_api_key_id = self.partner_api_key_id

        partner_fee_fixed_lovelace: int | None | Unset
        if isinstance(self.partner_fee_fixed_lovelace, Unset):
            partner_fee_fixed_lovelace = UNSET
        else:
            partner_fee_fixed_lovelace = self.partner_fee_fixed_lovelace

        partner_max_fee_lovelace: int | None | Unset
        if isinstance(self.partner_max_fee_lovelace, Unset):
            partner_max_fee_lovelace = UNSET
        else:
            partner_max_fee_lovelace = self.partner_max_fee_lovelace

        gero_fee_bps: int | None | Unset
        if isinstance(self.gero_fee_bps, Unset):
            gero_fee_bps = UNSET
        else:
            gero_fee_bps = self.gero_fee_bps

        gero_fee_fixed_lovelace: int | None | Unset
        if isinstance(self.gero_fee_fixed_lovelace, Unset):
            gero_fee_fixed_lovelace = UNSET
        else:
            gero_fee_fixed_lovelace = self.gero_fee_fixed_lovelace

        gero_fee_fixed_small_lovelace: int | None | Unset
        if isinstance(self.gero_fee_fixed_small_lovelace, Unset):
            gero_fee_fixed_small_lovelace = UNSET
        else:
            gero_fee_fixed_small_lovelace = self.gero_fee_fixed_small_lovelace

        partner_fee_fixed_small_lovelace: int | None | Unset
        if isinstance(self.partner_fee_fixed_small_lovelace, Unset):
            partner_fee_fixed_small_lovelace = UNSET
        else:
            partner_fee_fixed_small_lovelace = self.partner_fee_fixed_small_lovelace

        fee_tier_threshold_lovelace: int | None | Unset
        if isinstance(self.fee_tier_threshold_lovelace, Unset):
            fee_tier_threshold_lovelace = UNSET
        else:
            fee_tier_threshold_lovelace = self.fee_tier_threshold_lovelace

        route_policy: dict[str, Any] | None | Unset
        if isinstance(self.route_policy, Unset):
            route_policy = UNSET
        elif isinstance(self.route_policy, MarketDataRoutePolicy):
            route_policy = self.route_policy.to_dict()
        else:
            route_policy = self.route_policy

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

        def _parse_amount_in(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_in = _parse_amount_in(d.pop("amountIn", UNSET))

        def _parse_slippage_tolerance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        slippage_tolerance = _parse_slippage_tolerance(d.pop("slippageTolerance", UNSET))

        def _parse_auto_slippage(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_slippage = _parse_auto_slippage(d.pop("autoSlippage", UNSET))

        def _parse_max_hops(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_hops = _parse_max_hops(d.pop("maxHops", UNSET))

        def _parse_allow_split(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_split = _parse_allow_split(d.pop("allowSplit", UNSET))

        def _parse_allow_unverified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_unverified = _parse_allow_unverified(d.pop("allowUnverified", UNSET))

        def _parse_exclude_dexes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exclude_dexes_type_0 = cast(list[str], data)

                return exclude_dexes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        exclude_dexes = _parse_exclude_dexes(d.pop("excludeDexes", UNSET))

        def _parse_sender_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_address = _parse_sender_address(d.pop("senderAddress", UNSET))

        def _parse_partner_payout_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_payout_address = _parse_partner_payout_address(d.pop("partnerPayoutAddress", UNSET))

        def _parse_partner_fee_bps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        partner_fee_bps = _parse_partner_fee_bps(d.pop("partnerFeeBps", UNSET))

        def _parse_partner_api_key_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_api_key_id = _parse_partner_api_key_id(d.pop("partnerApiKeyId", UNSET))

        def _parse_partner_fee_fixed_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        partner_fee_fixed_lovelace = _parse_partner_fee_fixed_lovelace(d.pop("partnerFeeFixedLovelace", UNSET))

        def _parse_partner_max_fee_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        partner_max_fee_lovelace = _parse_partner_max_fee_lovelace(d.pop("partnerMaxFeeLovelace", UNSET))

        def _parse_gero_fee_bps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gero_fee_bps = _parse_gero_fee_bps(d.pop("geroFeeBps", UNSET))

        def _parse_gero_fee_fixed_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gero_fee_fixed_lovelace = _parse_gero_fee_fixed_lovelace(d.pop("geroFeeFixedLovelace", UNSET))

        def _parse_gero_fee_fixed_small_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gero_fee_fixed_small_lovelace = _parse_gero_fee_fixed_small_lovelace(d.pop("geroFeeFixedSmallLovelace", UNSET))

        def _parse_partner_fee_fixed_small_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        partner_fee_fixed_small_lovelace = _parse_partner_fee_fixed_small_lovelace(
            d.pop("partnerFeeFixedSmallLovelace", UNSET)
        )

        def _parse_fee_tier_threshold_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fee_tier_threshold_lovelace = _parse_fee_tier_threshold_lovelace(d.pop("feeTierThresholdLovelace", UNSET))

        def _parse_route_policy(data: object) -> MarketDataRoutePolicy | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                route_policy_type_0 = MarketDataRoutePolicy.from_dict(data)

                return route_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataRoutePolicy | None | Unset, data)

        route_policy = _parse_route_policy(d.pop("routePolicy", UNSET))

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
