from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_d_app_blueprint_event_granularity import MarketDataDAppBlueprintEventGranularity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_datum_schema import MarketDataDatumSchema


T = TypeVar("T", bound="MarketDataDAppBlueprint")


@_attrs_define
class MarketDataDAppBlueprint:
    """
    Attributes:
        id (None | str | Unset):
        display_name (None | str | Unset):
        enabled (bool | None | Unset):
        persist_events (bool | None | Unset):
        event_granularity (MarketDataDAppBlueprintEventGranularity | Unset):
        owner_org_id (None | Unset | UUID):
        script_hashes (list[str] | None | Unset):
        addresses (list[str] | None | Unset):
        staking_credentials (list[str] | None | Unset):
        policy_ids (list[str] | None | Unset):
        datum_schema (MarketDataDatumSchema | None | Unset):
        web_socket_topic (None | str | Unset):
        resolved_credentials (list[str] | None | Unset):
    """

    id: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    enabled: bool | None | Unset = UNSET
    persist_events: bool | None | Unset = UNSET
    event_granularity: MarketDataDAppBlueprintEventGranularity | Unset = UNSET
    owner_org_id: None | Unset | UUID = UNSET
    script_hashes: list[str] | None | Unset = UNSET
    addresses: list[str] | None | Unset = UNSET
    staking_credentials: list[str] | None | Unset = UNSET
    policy_ids: list[str] | None | Unset = UNSET
    datum_schema: MarketDataDatumSchema | None | Unset = UNSET
    web_socket_topic: None | str | Unset = UNSET
    resolved_credentials: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_datum_schema import MarketDataDatumSchema

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        persist_events: bool | None | Unset
        if isinstance(self.persist_events, Unset):
            persist_events = UNSET
        else:
            persist_events = self.persist_events

        event_granularity: str | Unset = UNSET
        if not isinstance(self.event_granularity, Unset):
            event_granularity = self.event_granularity.value

        owner_org_id: None | str | Unset
        if isinstance(self.owner_org_id, Unset):
            owner_org_id = UNSET
        elif isinstance(self.owner_org_id, UUID):
            owner_org_id = str(self.owner_org_id)
        else:
            owner_org_id = self.owner_org_id

        script_hashes: list[str] | None | Unset
        if isinstance(self.script_hashes, Unset):
            script_hashes = UNSET
        elif isinstance(self.script_hashes, list):
            script_hashes = self.script_hashes

        else:
            script_hashes = self.script_hashes

        addresses: list[str] | None | Unset
        if isinstance(self.addresses, Unset):
            addresses = UNSET
        elif isinstance(self.addresses, list):
            addresses = self.addresses

        else:
            addresses = self.addresses

        staking_credentials: list[str] | None | Unset
        if isinstance(self.staking_credentials, Unset):
            staking_credentials = UNSET
        elif isinstance(self.staking_credentials, list):
            staking_credentials = self.staking_credentials

        else:
            staking_credentials = self.staking_credentials

        policy_ids: list[str] | None | Unset
        if isinstance(self.policy_ids, Unset):
            policy_ids = UNSET
        elif isinstance(self.policy_ids, list):
            policy_ids = self.policy_ids

        else:
            policy_ids = self.policy_ids

        datum_schema: dict[str, Any] | None | Unset
        if isinstance(self.datum_schema, Unset):
            datum_schema = UNSET
        elif isinstance(self.datum_schema, MarketDataDatumSchema):
            datum_schema = self.datum_schema.to_dict()
        else:
            datum_schema = self.datum_schema

        web_socket_topic: None | str | Unset
        if isinstance(self.web_socket_topic, Unset):
            web_socket_topic = UNSET
        else:
            web_socket_topic = self.web_socket_topic

        resolved_credentials: list[str] | None | Unset
        if isinstance(self.resolved_credentials, Unset):
            resolved_credentials = UNSET
        elif isinstance(self.resolved_credentials, list):
            resolved_credentials = self.resolved_credentials

        else:
            resolved_credentials = self.resolved_credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if persist_events is not UNSET:
            field_dict["persistEvents"] = persist_events
        if event_granularity is not UNSET:
            field_dict["eventGranularity"] = event_granularity
        if owner_org_id is not UNSET:
            field_dict["ownerOrgId"] = owner_org_id
        if script_hashes is not UNSET:
            field_dict["scriptHashes"] = script_hashes
        if addresses is not UNSET:
            field_dict["addresses"] = addresses
        if staking_credentials is not UNSET:
            field_dict["stakingCredentials"] = staking_credentials
        if policy_ids is not UNSET:
            field_dict["policyIds"] = policy_ids
        if datum_schema is not UNSET:
            field_dict["datumSchema"] = datum_schema
        if web_socket_topic is not UNSET:
            field_dict["webSocketTopic"] = web_socket_topic
        if resolved_credentials is not UNSET:
            field_dict["resolvedCredentials"] = resolved_credentials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_datum_schema import MarketDataDatumSchema

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("enabled", UNSET))

        def _parse_persist_events(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        persist_events = _parse_persist_events(d.pop("persistEvents", UNSET))

        _event_granularity = d.pop("eventGranularity", UNSET)
        event_granularity: MarketDataDAppBlueprintEventGranularity | Unset
        if isinstance(_event_granularity, Unset):
            event_granularity = UNSET
        else:
            event_granularity = MarketDataDAppBlueprintEventGranularity(_event_granularity)

        def _parse_owner_org_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_org_id_type_0 = UUID(data)

                return owner_org_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_org_id = _parse_owner_org_id(d.pop("ownerOrgId", UNSET))

        def _parse_script_hashes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                script_hashes_type_0 = cast(list[str], data)

                return script_hashes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        script_hashes = _parse_script_hashes(d.pop("scriptHashes", UNSET))

        def _parse_addresses(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                addresses_type_0 = cast(list[str], data)

                return addresses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        addresses = _parse_addresses(d.pop("addresses", UNSET))

        def _parse_staking_credentials(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                staking_credentials_type_0 = cast(list[str], data)

                return staking_credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        staking_credentials = _parse_staking_credentials(d.pop("stakingCredentials", UNSET))

        def _parse_policy_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                policy_ids_type_0 = cast(list[str], data)

                return policy_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        policy_ids = _parse_policy_ids(d.pop("policyIds", UNSET))

        def _parse_datum_schema(data: object) -> MarketDataDatumSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                datum_schema_type_0 = MarketDataDatumSchema.from_dict(data)

                return datum_schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataDatumSchema | None | Unset, data)

        datum_schema = _parse_datum_schema(d.pop("datumSchema", UNSET))

        def _parse_web_socket_topic(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        web_socket_topic = _parse_web_socket_topic(d.pop("webSocketTopic", UNSET))

        def _parse_resolved_credentials(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                resolved_credentials_type_0 = cast(list[str], data)

                return resolved_credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        resolved_credentials = _parse_resolved_credentials(d.pop("resolvedCredentials", UNSET))

        market_data_d_app_blueprint = cls(
            id=id,
            display_name=display_name,
            enabled=enabled,
            persist_events=persist_events,
            event_granularity=event_granularity,
            owner_org_id=owner_org_id,
            script_hashes=script_hashes,
            addresses=addresses,
            staking_credentials=staking_credentials,
            policy_ids=policy_ids,
            datum_schema=datum_schema,
            web_socket_topic=web_socket_topic,
            resolved_credentials=resolved_credentials,
        )

        market_data_d_app_blueprint.additional_properties = d
        return market_data_d_app_blueprint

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
