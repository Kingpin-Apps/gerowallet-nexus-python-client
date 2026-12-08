from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SidecarDustStateSnapshotResponse")


@_attrs_define
class SidecarDustStateSnapshotResponse:
    """
    Attributes:
        serialized_state (None | str | Unset):
        applied_index (None | str | Unset):
        chain_time_ms (int | None | Unset):
        saved_at_ms (int | None | Unset):
        sdk_version (None | str | Unset):
        chain_generation (int | None | Unset):
        genesis_hash (None | str | Unset):
    """

    serialized_state: None | str | Unset = UNSET
    applied_index: None | str | Unset = UNSET
    chain_time_ms: int | None | Unset = UNSET
    saved_at_ms: int | None | Unset = UNSET
    sdk_version: None | str | Unset = UNSET
    chain_generation: int | None | Unset = UNSET
    genesis_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        serialized_state: None | str | Unset
        if isinstance(self.serialized_state, Unset):
            serialized_state = UNSET
        else:
            serialized_state = self.serialized_state

        applied_index: None | str | Unset
        if isinstance(self.applied_index, Unset):
            applied_index = UNSET
        else:
            applied_index = self.applied_index

        chain_time_ms: int | None | Unset
        if isinstance(self.chain_time_ms, Unset):
            chain_time_ms = UNSET
        else:
            chain_time_ms = self.chain_time_ms

        saved_at_ms: int | None | Unset
        if isinstance(self.saved_at_ms, Unset):
            saved_at_ms = UNSET
        else:
            saved_at_ms = self.saved_at_ms

        sdk_version: None | str | Unset
        if isinstance(self.sdk_version, Unset):
            sdk_version = UNSET
        else:
            sdk_version = self.sdk_version

        chain_generation: int | None | Unset
        if isinstance(self.chain_generation, Unset):
            chain_generation = UNSET
        else:
            chain_generation = self.chain_generation

        genesis_hash: None | str | Unset
        if isinstance(self.genesis_hash, Unset):
            genesis_hash = UNSET
        else:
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

        def _parse_serialized_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serialized_state = _parse_serialized_state(d.pop("serialized_state", UNSET))

        def _parse_applied_index(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        applied_index = _parse_applied_index(d.pop("applied_index", UNSET))

        def _parse_chain_time_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        chain_time_ms = _parse_chain_time_ms(d.pop("chain_time_ms", UNSET))

        def _parse_saved_at_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        saved_at_ms = _parse_saved_at_ms(d.pop("saved_at_ms", UNSET))

        def _parse_sdk_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sdk_version = _parse_sdk_version(d.pop("sdk_version", UNSET))

        def _parse_chain_generation(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        chain_generation = _parse_chain_generation(d.pop("chain_generation", UNSET))

        def _parse_genesis_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        genesis_hash = _parse_genesis_hash(d.pop("genesis_hash", UNSET))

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
