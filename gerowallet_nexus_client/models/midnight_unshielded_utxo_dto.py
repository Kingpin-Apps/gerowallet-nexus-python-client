from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MidnightUnshieldedUtxoDto")


@_attrs_define
class MidnightUnshieldedUtxoDto:
    """
    Attributes:
        owner (str | Unset):
        token_type (str | Unset):
        value (str | Unset):
        intent_hash (str | Unset):
        output_index (int | Unset):
        ctime (int | Unset):
        initial_nonce (str | Unset):
        registered_for_dust_generation (bool | Unset):
    """

    owner: str | Unset = UNSET
    token_type: str | Unset = UNSET
    value: str | Unset = UNSET
    intent_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    ctime: int | Unset = UNSET
    initial_nonce: str | Unset = UNSET
    registered_for_dust_generation: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        owner = self.owner

        token_type = self.token_type

        value = self.value

        intent_hash = self.intent_hash

        output_index = self.output_index

        ctime = self.ctime

        initial_nonce = self.initial_nonce

        registered_for_dust_generation = self.registered_for_dust_generation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if owner is not UNSET:
            field_dict["owner"] = owner
        if token_type is not UNSET:
            field_dict["token_type"] = token_type
        if value is not UNSET:
            field_dict["value"] = value
        if intent_hash is not UNSET:
            field_dict["intent_hash"] = intent_hash
        if output_index is not UNSET:
            field_dict["output_index"] = output_index
        if ctime is not UNSET:
            field_dict["ctime"] = ctime
        if initial_nonce is not UNSET:
            field_dict["initial_nonce"] = initial_nonce
        if registered_for_dust_generation is not UNSET:
            field_dict["registered_for_dust_generation"] = registered_for_dust_generation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        owner = d.pop("owner", UNSET)

        token_type = d.pop("token_type", UNSET)

        value = d.pop("value", UNSET)

        intent_hash = d.pop("intent_hash", UNSET)

        output_index = d.pop("output_index", UNSET)

        ctime = d.pop("ctime", UNSET)

        initial_nonce = d.pop("initial_nonce", UNSET)

        registered_for_dust_generation = d.pop("registered_for_dust_generation", UNSET)

        midnight_unshielded_utxo_dto = cls(
            owner=owner,
            token_type=token_type,
            value=value,
            intent_hash=intent_hash,
            output_index=output_index,
            ctime=ctime,
            initial_nonce=initial_nonce,
            registered_for_dust_generation=registered_for_dust_generation,
        )

        midnight_unshielded_utxo_dto.additional_properties = d
        return midnight_unshielded_utxo_dto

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
