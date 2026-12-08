from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MidnightUnshieldedUtxoDto")


@_attrs_define
class MidnightUnshieldedUtxoDto:
    """
    Attributes:
        owner (None | str | Unset):
        token_type (None | str | Unset):
        value (None | str | Unset):
        intent_hash (None | str | Unset):
        output_index (int | None | Unset):
        ctime (int | None | Unset):
        initial_nonce (None | str | Unset):
        registered_for_dust_generation (bool | None | Unset):
    """

    owner: None | str | Unset = UNSET
    token_type: None | str | Unset = UNSET
    value: None | str | Unset = UNSET
    intent_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    ctime: int | None | Unset = UNSET
    initial_nonce: None | str | Unset = UNSET
    registered_for_dust_generation: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        owner: None | str | Unset
        if isinstance(self.owner, Unset):
            owner = UNSET
        else:
            owner = self.owner

        token_type: None | str | Unset
        if isinstance(self.token_type, Unset):
            token_type = UNSET
        else:
            token_type = self.token_type

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        intent_hash: None | str | Unset
        if isinstance(self.intent_hash, Unset):
            intent_hash = UNSET
        else:
            intent_hash = self.intent_hash

        output_index: int | None | Unset
        if isinstance(self.output_index, Unset):
            output_index = UNSET
        else:
            output_index = self.output_index

        ctime: int | None | Unset
        if isinstance(self.ctime, Unset):
            ctime = UNSET
        else:
            ctime = self.ctime

        initial_nonce: None | str | Unset
        if isinstance(self.initial_nonce, Unset):
            initial_nonce = UNSET
        else:
            initial_nonce = self.initial_nonce

        registered_for_dust_generation: bool | None | Unset
        if isinstance(self.registered_for_dust_generation, Unset):
            registered_for_dust_generation = UNSET
        else:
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

        def _parse_owner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner = _parse_owner(d.pop("owner", UNSET))

        def _parse_token_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_type = _parse_token_type(d.pop("token_type", UNSET))

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_intent_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        intent_hash = _parse_intent_hash(d.pop("intent_hash", UNSET))

        def _parse_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_index = _parse_output_index(d.pop("output_index", UNSET))

        def _parse_ctime(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ctime = _parse_ctime(d.pop("ctime", UNSET))

        def _parse_initial_nonce(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        initial_nonce = _parse_initial_nonce(d.pop("initial_nonce", UNSET))

        def _parse_registered_for_dust_generation(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        registered_for_dust_generation = _parse_registered_for_dust_generation(
            d.pop("registered_for_dust_generation", UNSET)
        )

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
