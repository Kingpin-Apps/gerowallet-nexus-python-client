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
        id (str | Unset):
        display_name (str | Unset):
        enabled (bool | Unset):
        persist_events (bool | Unset):
        event_granularity (MarketDataDAppBlueprintEventGranularity | Unset):
        owner_org_id (UUID | Unset):
        script_hashes (list[str] | Unset):
        addresses (list[str] | Unset):
        staking_credentials (list[str] | Unset):
        policy_ids (list[str] | Unset):
        datum_schema (MarketDataDatumSchema | Unset):
        web_socket_topic (str | Unset):
        resolved_credentials (list[str] | Unset):
    """

    id: str | Unset = UNSET
    display_name: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    persist_events: bool | Unset = UNSET
    event_granularity: MarketDataDAppBlueprintEventGranularity | Unset = UNSET
    owner_org_id: UUID | Unset = UNSET
    script_hashes: list[str] | Unset = UNSET
    addresses: list[str] | Unset = UNSET
    staking_credentials: list[str] | Unset = UNSET
    policy_ids: list[str] | Unset = UNSET
    datum_schema: MarketDataDatumSchema | Unset = UNSET
    web_socket_topic: str | Unset = UNSET
    resolved_credentials: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        display_name = self.display_name

        enabled = self.enabled

        persist_events = self.persist_events

        event_granularity: str | Unset = UNSET
        if not isinstance(self.event_granularity, Unset):
            event_granularity = self.event_granularity.value

        owner_org_id: str | Unset = UNSET
        if not isinstance(self.owner_org_id, Unset):
            owner_org_id = str(self.owner_org_id)

        script_hashes: list[str] | Unset = UNSET
        if not isinstance(self.script_hashes, Unset):
            script_hashes = self.script_hashes

        addresses: list[str] | Unset = UNSET
        if not isinstance(self.addresses, Unset):
            addresses = self.addresses

        staking_credentials: list[str] | Unset = UNSET
        if not isinstance(self.staking_credentials, Unset):
            staking_credentials = self.staking_credentials

        policy_ids: list[str] | Unset = UNSET
        if not isinstance(self.policy_ids, Unset):
            policy_ids = self.policy_ids

        datum_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.datum_schema, Unset):
            datum_schema = self.datum_schema.to_dict()

        web_socket_topic = self.web_socket_topic

        resolved_credentials: list[str] | Unset = UNSET
        if not isinstance(self.resolved_credentials, Unset):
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
        id = d.pop("id", UNSET)

        display_name = d.pop("displayName", UNSET)

        enabled = d.pop("enabled", UNSET)

        persist_events = d.pop("persistEvents", UNSET)

        _event_granularity = d.pop("eventGranularity", UNSET)
        event_granularity: MarketDataDAppBlueprintEventGranularity | Unset
        if isinstance(_event_granularity, Unset):
            event_granularity = UNSET
        else:
            event_granularity = MarketDataDAppBlueprintEventGranularity(_event_granularity)

        _owner_org_id = d.pop("ownerOrgId", UNSET)
        owner_org_id: UUID | Unset
        if isinstance(_owner_org_id, Unset):
            owner_org_id = UNSET
        else:
            owner_org_id = UUID(_owner_org_id)

        script_hashes = cast(list[str], d.pop("scriptHashes", UNSET))

        addresses = cast(list[str], d.pop("addresses", UNSET))

        staking_credentials = cast(list[str], d.pop("stakingCredentials", UNSET))

        policy_ids = cast(list[str], d.pop("policyIds", UNSET))

        _datum_schema = d.pop("datumSchema", UNSET)
        datum_schema: MarketDataDatumSchema | Unset
        if isinstance(_datum_schema, Unset):
            datum_schema = UNSET
        else:
            datum_schema = MarketDataDatumSchema.from_dict(_datum_schema)

        web_socket_topic = d.pop("webSocketTopic", UNSET)

        resolved_credentials = cast(list[str], d.pop("resolvedCredentials", UNSET))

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
