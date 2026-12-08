from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChainIdentityDto")


@_attrs_define
class ChainIdentityDto:
    """
    Attributes:
        network (str | Unset):
        chain_generation (int | Unset):
        genesis_hash (str | Unset):
    """

    network: str | Unset = UNSET
    chain_generation: int | Unset = UNSET
    genesis_hash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network = self.network

        chain_generation = self.chain_generation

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
        network = d.pop("network", UNSET)

        chain_generation = d.pop("chain_generation", UNSET)

        genesis_hash = d.pop("genesis_hash", UNSET)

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
