from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SidecarDustStateSnapshotResponse")


@_attrs_define
class SidecarDustStateSnapshotResponse:
    """
    Attributes:
        serialized_state (str | Unset):
        applied_index (str | Unset):
        chain_time_ms (int | Unset):
        saved_at_ms (int | Unset):
        sdk_version (str | Unset):
        chain_generation (int | Unset):
        genesis_hash (str | Unset):
    """

    serialized_state: str | Unset = UNSET
    applied_index: str | Unset = UNSET
    chain_time_ms: int | Unset = UNSET
    saved_at_ms: int | Unset = UNSET
    sdk_version: str | Unset = UNSET
    chain_generation: int | Unset = UNSET
    genesis_hash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        serialized_state = self.serialized_state

        applied_index = self.applied_index

        chain_time_ms = self.chain_time_ms

        saved_at_ms = self.saved_at_ms

        sdk_version = self.sdk_version

        chain_generation = self.chain_generation

        genesis_hash = self.genesis_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if serialized_state is not UNSET:
            field_dict["serialized_state"] = serialized_state
        if applied_index is not UNSET:
            field_dict["applied_index"] = applied_index
        if chain_time_ms is not UNSET:
            field_dict["chain_time_ms"] = chain_time_ms
        if saved_at_ms is not UNSET:
            field_dict["saved_at_ms"] = saved_at_ms
        if sdk_version is not UNSET:
            field_dict["sdk_version"] = sdk_version
        if chain_generation is not UNSET:
            field_dict["chain_generation"] = chain_generation
        if genesis_hash is not UNSET:
            field_dict["genesis_hash"] = genesis_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        serialized_state = d.pop("serialized_state", UNSET)

        applied_index = d.pop("applied_index", UNSET)

        chain_time_ms = d.pop("chain_time_ms", UNSET)

        saved_at_ms = d.pop("saved_at_ms", UNSET)

        sdk_version = d.pop("sdk_version", UNSET)

        chain_generation = d.pop("chain_generation", UNSET)

        genesis_hash = d.pop("genesis_hash", UNSET)

        sidecar_dust_state_snapshot_response = cls(
            serialized_state=serialized_state,
            applied_index=applied_index,
            chain_time_ms=chain_time_ms,
            saved_at_ms=saved_at_ms,
            sdk_version=sdk_version,
            chain_generation=chain_generation,
            genesis_hash=genesis_hash,
        )

        sidecar_dust_state_snapshot_response.additional_properties = d
        return sidecar_dust_state_snapshot_response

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
