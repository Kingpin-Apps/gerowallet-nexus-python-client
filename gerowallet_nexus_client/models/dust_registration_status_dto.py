from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DustRegistrationStatusDto")


@_attrs_define
class DustRegistrationStatusDto:
    """
    Attributes:
        cardano_reward_address (None | str | Unset):
        dust_address (None | str | Unset):
        registered (bool | None | Unset):
        night_balance (None | str | Unset):
        generation_rate (None | str | Unset):
        max_capacity (None | str | Unset):
        current_capacity (None | str | Unset):
        registration_utxo_tx_hash (None | str | Unset):
        registration_utxo_output_index (int | None | Unset):
    """

    cardano_reward_address: None | str | Unset = UNSET
    dust_address: None | str | Unset = UNSET
    registered: bool | None | Unset = UNSET
    night_balance: None | str | Unset = UNSET
    generation_rate: None | str | Unset = UNSET
    max_capacity: None | str | Unset = UNSET
    current_capacity: None | str | Unset = UNSET
    registration_utxo_tx_hash: None | str | Unset = UNSET
    registration_utxo_output_index: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cardano_reward_address: None | str | Unset
        if isinstance(self.cardano_reward_address, Unset):
            cardano_reward_address = UNSET
        else:
            cardano_reward_address = self.cardano_reward_address

        dust_address: None | str | Unset
        if isinstance(self.dust_address, Unset):
            dust_address = UNSET
        else:
            dust_address = self.dust_address

        registered: bool | None | Unset
        if isinstance(self.registered, Unset):
            registered = UNSET
        else:
            registered = self.registered

        night_balance: None | str | Unset
        if isinstance(self.night_balance, Unset):
            night_balance = UNSET
        else:
            night_balance = self.night_balance

        generation_rate: None | str | Unset
        if isinstance(self.generation_rate, Unset):
            generation_rate = UNSET
        else:
            generation_rate = self.generation_rate

        max_capacity: None | str | Unset
        if isinstance(self.max_capacity, Unset):
            max_capacity = UNSET
        else:
            max_capacity = self.max_capacity

        current_capacity: None | str | Unset
        if isinstance(self.current_capacity, Unset):
            current_capacity = UNSET
        else:
            current_capacity = self.current_capacity

        registration_utxo_tx_hash: None | str | Unset
        if isinstance(self.registration_utxo_tx_hash, Unset):
            registration_utxo_tx_hash = UNSET
        else:
            registration_utxo_tx_hash = self.registration_utxo_tx_hash

        registration_utxo_output_index: int | None | Unset
        if isinstance(self.registration_utxo_output_index, Unset):
            registration_utxo_output_index = UNSET
        else:
            registration_utxo_output_index = self.registration_utxo_output_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cardano_reward_address is not UNSET:
            field_dict["cardano_reward_address"] = cardano_reward_address
        if dust_address is not UNSET:
            field_dict["dust_address"] = dust_address
        if registered is not UNSET:
            field_dict["registered"] = registered
        if night_balance is not UNSET:
            field_dict["night_balance"] = night_balance
        if generation_rate is not UNSET:
            field_dict["generation_rate"] = generation_rate
        if max_capacity is not UNSET:
            field_dict["max_capacity"] = max_capacity
        if current_capacity is not UNSET:
            field_dict["current_capacity"] = current_capacity
        if registration_utxo_tx_hash is not UNSET:
            field_dict["registration_utxo_tx_hash"] = registration_utxo_tx_hash
        if registration_utxo_output_index is not UNSET:
            field_dict["registration_utxo_output_index"] = registration_utxo_output_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cardano_reward_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cardano_reward_address = _parse_cardano_reward_address(d.pop("cardano_reward_address", UNSET))

        def _parse_dust_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dust_address = _parse_dust_address(d.pop("dust_address", UNSET))

        def _parse_registered(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        registered = _parse_registered(d.pop("registered", UNSET))

        def _parse_night_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        night_balance = _parse_night_balance(d.pop("night_balance", UNSET))

        def _parse_generation_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        generation_rate = _parse_generation_rate(d.pop("generation_rate", UNSET))

        def _parse_max_capacity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_capacity = _parse_max_capacity(d.pop("max_capacity", UNSET))

        def _parse_current_capacity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        current_capacity = _parse_current_capacity(d.pop("current_capacity", UNSET))

        def _parse_registration_utxo_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        registration_utxo_tx_hash = _parse_registration_utxo_tx_hash(d.pop("registration_utxo_tx_hash", UNSET))

        def _parse_registration_utxo_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        registration_utxo_output_index = _parse_registration_utxo_output_index(
            d.pop("registration_utxo_output_index", UNSET)
        )

        dust_registration_status_dto = cls(
            cardano_reward_address=cardano_reward_address,
            dust_address=dust_address,
            registered=registered,
            night_balance=night_balance,
            generation_rate=generation_rate,
            max_capacity=max_capacity,
            current_capacity=current_capacity,
            registration_utxo_tx_hash=registration_utxo_tx_hash,
            registration_utxo_output_index=registration_utxo_output_index,
        )

        dust_registration_status_dto.additional_properties = d
        return dust_registration_status_dto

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
