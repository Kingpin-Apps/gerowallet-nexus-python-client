from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DustRegistrationStatusDto")


@_attrs_define
class DustRegistrationStatusDto:
    """
    Attributes:
        cardano_reward_address (str | Unset):
        dust_address (str | Unset):
        registered (bool | Unset):
        night_balance (str | Unset):
        generation_rate (str | Unset):
        max_capacity (str | Unset):
        current_capacity (str | Unset):
        registration_utxo_tx_hash (str | Unset):
        registration_utxo_output_index (int | Unset):
    """

    cardano_reward_address: str | Unset = UNSET
    dust_address: str | Unset = UNSET
    registered: bool | Unset = UNSET
    night_balance: str | Unset = UNSET
    generation_rate: str | Unset = UNSET
    max_capacity: str | Unset = UNSET
    current_capacity: str | Unset = UNSET
    registration_utxo_tx_hash: str | Unset = UNSET
    registration_utxo_output_index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cardano_reward_address = self.cardano_reward_address

        dust_address = self.dust_address

        registered = self.registered

        night_balance = self.night_balance

        generation_rate = self.generation_rate

        max_capacity = self.max_capacity

        current_capacity = self.current_capacity

        registration_utxo_tx_hash = self.registration_utxo_tx_hash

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
        cardano_reward_address = d.pop("cardano_reward_address", UNSET)

        dust_address = d.pop("dust_address", UNSET)

        registered = d.pop("registered", UNSET)

        night_balance = d.pop("night_balance", UNSET)

        generation_rate = d.pop("generation_rate", UNSET)

        max_capacity = d.pop("max_capacity", UNSET)

        current_capacity = d.pop("current_capacity", UNSET)

        registration_utxo_tx_hash = d.pop("registration_utxo_tx_hash", UNSET)

        registration_utxo_output_index = d.pop("registration_utxo_output_index", UNSET)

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
