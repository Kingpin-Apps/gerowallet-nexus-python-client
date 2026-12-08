from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_build_tx_request_order_type import MarketDataBuildTxRequestOrderType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_aggregator_route import MarketDataAggregatorRoute
    from ..models.market_data_route_policy import MarketDataRoutePolicy
    from ..models.market_data_utxo_input import MarketDataUtxoInput


T = TypeVar("T", bound="MarketDataBuildTxRequest")


@_attrs_define
class MarketDataBuildTxRequest:
    """
    Attributes:
        route (MarketDataAggregatorRoute | Unset):
        sender_address (str | Unset):
        change_address (str | Unset):
        utxos (list[MarketDataUtxoInput] | Unset):
        consumer_id (str | Unset):
        auth_type (str | Unset):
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
        partner_display_name (str | Unset):
        route_policy (MarketDataRoutePolicy | Unset):
        allow_experimental (bool | Unset):
        order_type (MarketDataBuildTxRequestOrderType | Unset):
        expires_at_ms (int | Unset):
    """

    route: MarketDataAggregatorRoute | Unset = UNSET
    sender_address: str | Unset = UNSET
    change_address: str | Unset = UNSET
    utxos: list[MarketDataUtxoInput] | Unset = UNSET
    consumer_id: str | Unset = UNSET
    auth_type: str | Unset = UNSET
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
    partner_display_name: str | Unset = UNSET
    route_policy: MarketDataRoutePolicy | Unset = UNSET
    allow_experimental: bool | Unset = UNSET
    order_type: MarketDataBuildTxRequestOrderType | Unset = UNSET
    expires_at_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        route: dict[str, Any] | Unset = UNSET
        if not isinstance(self.route, Unset):
            route = self.route.to_dict()

        sender_address = self.sender_address

        change_address = self.change_address

        utxos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.utxos, Unset):
            utxos = []
            for utxos_item_data in self.utxos:
                utxos_item = utxos_item_data.to_dict()
                utxos.append(utxos_item)

        consumer_id = self.consumer_id

        auth_type = self.auth_type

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

        partner_display_name = self.partner_display_name

        route_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.route_policy, Unset):
            route_policy = self.route_policy.to_dict()

        allow_experimental = self.allow_experimental

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type.value

        expires_at_ms = self.expires_at_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if route is not UNSET:
            field_dict["route"] = route
        if sender_address is not UNSET:
            field_dict["senderAddress"] = sender_address
        if change_address is not UNSET:
            field_dict["changeAddress"] = change_address
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if consumer_id is not UNSET:
            field_dict["consumerId"] = consumer_id
        if auth_type is not UNSET:
            field_dict["authType"] = auth_type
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
        if partner_display_name is not UNSET:
            field_dict["partnerDisplayName"] = partner_display_name
        if route_policy is not UNSET:
            field_dict["routePolicy"] = route_policy
        if allow_experimental is not UNSET:
            field_dict["allowExperimental"] = allow_experimental
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if expires_at_ms is not UNSET:
            field_dict["expiresAtMs"] = expires_at_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_aggregator_route import MarketDataAggregatorRoute
        from ..models.market_data_route_policy import MarketDataRoutePolicy
        from ..models.market_data_utxo_input import MarketDataUtxoInput

        d = dict(src_dict)
        _route = d.pop("route", UNSET)
        route: MarketDataAggregatorRoute | Unset
        if isinstance(_route, Unset):
            route = UNSET
        else:
            route = MarketDataAggregatorRoute.from_dict(_route)

        sender_address = d.pop("senderAddress", UNSET)

        change_address = d.pop("changeAddress", UNSET)

        _utxos = d.pop("utxos", UNSET)
        utxos: list[MarketDataUtxoInput] | Unset = UNSET
        if _utxos is not UNSET:
            utxos = []
            for utxos_item_data in _utxos:
                utxos_item = MarketDataUtxoInput.from_dict(utxos_item_data)

                utxos.append(utxos_item)

        consumer_id = d.pop("consumerId", UNSET)

        auth_type = d.pop("authType", UNSET)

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

        partner_display_name = d.pop("partnerDisplayName", UNSET)

        _route_policy = d.pop("routePolicy", UNSET)
        route_policy: MarketDataRoutePolicy | Unset
        if isinstance(_route_policy, Unset):
            route_policy = UNSET
        else:
            route_policy = MarketDataRoutePolicy.from_dict(_route_policy)

        allow_experimental = d.pop("allowExperimental", UNSET)

        _order_type = d.pop("orderType", UNSET)
        order_type: MarketDataBuildTxRequestOrderType | Unset
        if isinstance(_order_type, Unset):
            order_type = UNSET
        else:
            order_type = MarketDataBuildTxRequestOrderType(_order_type)

        expires_at_ms = d.pop("expiresAtMs", UNSET)

        market_data_build_tx_request = cls(
            route=route,
            sender_address=sender_address,
            change_address=change_address,
            utxos=utxos,
            consumer_id=consumer_id,
            auth_type=auth_type,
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
            partner_display_name=partner_display_name,
            route_policy=route_policy,
            allow_experimental=allow_experimental,
            order_type=order_type,
            expires_at_ms=expires_at_ms,
        )

        market_data_build_tx_request.additional_properties = d
        return market_data_build_tx_request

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
