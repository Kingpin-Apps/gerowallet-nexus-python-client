from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChainIdentityDto")


@_attrs_define
class ChainIdentityDto:
    """
    Attributes:
        network (None | str | Unset):
        chain_generation (int | None | Unset):
        genesis_hash (None | str | Unset):
    """

    network: None | str | Unset = UNSET
    chain_generation: int | None | Unset = UNSET
    genesis_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network: None | str | Unset
        if isinstance(self.network, Unset):
            network = UNSET
        else:
            network = self.network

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
        if network is not UNSET:
            field_dict["network"] = network
        if chain_generation is not UNSET:
            field_dict["chain_generation"] = chain_generation
        if genesis_hash is not UNSET:
            field_dict["genesis_hash"] = genesis_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_network(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        network = _parse_network(d.pop("network", UNSET))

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

        chain_identity_dto = cls(
            network=network,
            chain_generation=chain_generation,
            genesis_hash=genesis_hash,
        )

        chain_identity_dto.additional_properties = d
        return chain_identity_dto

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
