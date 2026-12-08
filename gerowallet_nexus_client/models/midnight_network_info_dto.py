from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MidnightNetworkInfoDto")


@_attrs_define
class MidnightNetworkInfoDto:
    """
    Attributes:
        network_id (str | Unset):
        indexer_uri (str | Unset):
        indexer_ws_uri (str | Unset):
        prover_server_uri (str | Unset):
        substrate_node_uri (str | Unset):
        era (str | Unset):
        current_block_height (int | Unset):
    """

    network_id: str | Unset = UNSET
    indexer_uri: str | Unset = UNSET
    indexer_ws_uri: str | Unset = UNSET
    prover_server_uri: str | Unset = UNSET
    substrate_node_uri: str | Unset = UNSET
    era: str | Unset = UNSET
    current_block_height: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_id = self.network_id

        indexer_uri = self.indexer_uri

        indexer_ws_uri = self.indexer_ws_uri

        prover_server_uri = self.prover_server_uri

        substrate_node_uri = self.substrate_node_uri

        era = self.era

        current_block_height = self.current_block_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network_id is not UNSET:
            field_dict["networkId"] = network_id
        if indexer_uri is not UNSET:
            field_dict["indexerUri"] = indexer_uri
        if indexer_ws_uri is not UNSET:
            field_dict["indexerWsUri"] = indexer_ws_uri
        if prover_server_uri is not UNSET:
            field_dict["proverServerUri"] = prover_server_uri
        if substrate_node_uri is not UNSET:
            field_dict["substrateNodeUri"] = substrate_node_uri
        if era is not UNSET:
            field_dict["era"] = era
        if current_block_height is not UNSET:
            field_dict["currentBlockHeight"] = current_block_height

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_id = d.pop("networkId", UNSET)

        indexer_uri = d.pop("indexerUri", UNSET)

        indexer_ws_uri = d.pop("indexerWsUri", UNSET)

        prover_server_uri = d.pop("proverServerUri", UNSET)

        substrate_node_uri = d.pop("substrateNodeUri", UNSET)

        era = d.pop("era", UNSET)

        current_block_height = d.pop("currentBlockHeight", UNSET)

        midnight_network_info_dto = cls(
            network_id=network_id,
            indexer_uri=indexer_uri,
            indexer_ws_uri=indexer_ws_uri,
            prover_server_uri=prover_server_uri,
            substrate_node_uri=substrate_node_uri,
            era=era,
            current_block_height=current_block_height,
        )

        midnight_network_info_dto.additional_properties = d
        return midnight_network_info_dto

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
