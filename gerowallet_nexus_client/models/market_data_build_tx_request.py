from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        route (MarketDataAggregatorRoute | None | Unset):
        sender_address (None | str | Unset):
        change_address (None | str | Unset):
        utxos (list[MarketDataUtxoInput] | None | Unset):
        consumer_id (None | str | Unset):
        auth_type (None | str | Unset):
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
        partner_display_name (None | str | Unset):
        route_policy (MarketDataRoutePolicy | None | Unset):
        allow_experimental (bool | None | Unset):
        order_type (MarketDataBuildTxRequestOrderType | Unset):
        expires_at_ms (int | None | Unset):
    """

    route: MarketDataAggregatorRoute | None | Unset = UNSET
    sender_address: None | str | Unset = UNSET
    change_address: None | str | Unset = UNSET
    utxos: list[MarketDataUtxoInput] | None | Unset = UNSET
    consumer_id: None | str | Unset = UNSET
    auth_type: None | str | Unset = UNSET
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
    partner_display_name: None | str | Unset = UNSET
    route_policy: MarketDataRoutePolicy | None | Unset = UNSET
    allow_experimental: bool | None | Unset = UNSET
    order_type: MarketDataBuildTxRequestOrderType | Unset = UNSET
    expires_at_ms: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_aggregator_route import MarketDataAggregatorRoute
        from ..models.market_data_route_policy import MarketDataRoutePolicy

        route: dict[str, Any] | None | Unset
        if isinstance(self.route, Unset):
            route = UNSET
        elif isinstance(self.route, MarketDataAggregatorRoute):
            route = self.route.to_dict()
        else:
            route = self.route

        sender_address: None | str | Unset
        if isinstance(self.sender_address, Unset):
            sender_address = UNSET
        else:
            sender_address = self.sender_address

        change_address: None | str | Unset
        if isinstance(self.change_address, Unset):
            change_address = UNSET
        else:
            change_address = self.change_address

        utxos: list[dict[str, Any]] | None | Unset
        if isinstance(self.utxos, Unset):
            utxos = UNSET
        elif isinstance(self.utxos, list):
            utxos = []
            for utxos_type_0_item_data in self.utxos:
                utxos_type_0_item = utxos_type_0_item_data.to_dict()
                utxos.append(utxos_type_0_item)

        else:
            utxos = self.utxos

        consumer_id: None | str | Unset
        if isinstance(self.consumer_id, Unset):
            consumer_id = UNSET
        else:
            consumer_id = self.consumer_id

        auth_type: None | str | Unset
        if isinstance(self.auth_type, Unset):
            auth_type = UNSET
        else:
            auth_type = self.auth_type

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

        partner_display_name: None | str | Unset
        if isinstance(self.partner_display_name, Unset):
            partner_display_name = UNSET
        else:
            partner_display_name = self.partner_display_name

        route_policy: dict[str, Any] | None | Unset
        if isinstance(self.route_policy, Unset):
            route_policy = UNSET
        elif isinstance(self.route_policy, MarketDataRoutePolicy):
            route_policy = self.route_policy.to_dict()
        else:
            route_policy = self.route_policy

        allow_experimental: bool | None | Unset
        if isinstance(self.allow_experimental, Unset):
            allow_experimental = UNSET
        else:
            allow_experimental = self.allow_experimental

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type.value

        expires_at_ms: int | None | Unset
        if isinstance(self.expires_at_ms, Unset):
            expires_at_ms = UNSET
        else:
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

        def _parse_route(data: object) -> MarketDataAggregatorRoute | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                route_type_0 = MarketDataAggregatorRoute.from_dict(data)

                return route_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataAggregatorRoute | None | Unset, data)

        route = _parse_route(d.pop("route", UNSET))

        def _parse_sender_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_address = _parse_sender_address(d.pop("senderAddress", UNSET))

        def _parse_change_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change_address = _parse_change_address(d.pop("changeAddress", UNSET))

        def _parse_utxos(data: object) -> list[MarketDataUtxoInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                utxos_type_0 = []
                _utxos_type_0 = data
                for utxos_type_0_item_data in _utxos_type_0:
                    utxos_type_0_item = MarketDataUtxoInput.from_dict(utxos_type_0_item_data)

                    utxos_type_0.append(utxos_type_0_item)

                return utxos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataUtxoInput] | None | Unset, data)

        utxos = _parse_utxos(d.pop("utxos", UNSET))

        def _parse_consumer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        consumer_id = _parse_consumer_id(d.pop("consumerId", UNSET))

        def _parse_auth_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auth_type = _parse_auth_type(d.pop("authType", UNSET))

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

        def _parse_partner_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_display_name = _parse_partner_display_name(d.pop("partnerDisplayName", UNSET))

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

        def _parse_allow_experimental(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_experimental = _parse_allow_experimental(d.pop("allowExperimental", UNSET))

        _order_type = d.pop("orderType", UNSET)
        order_type: MarketDataBuildTxRequestOrderType | Unset
        if isinstance(_order_type, Unset):
            order_type = UNSET
        else:
            order_type = MarketDataBuildTxRequestOrderType(_order_type)

        def _parse_expires_at_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expires_at_ms = _parse_expires_at_ms(d.pop("expiresAtMs", UNSET))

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
