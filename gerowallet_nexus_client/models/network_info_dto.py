from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkInfoDto")


@_attrs_define
class NetworkInfoDto:
    """Static network / genesis parameters for a blockchain network

    Attributes:
        network_magic (int | Unset): Network magic identifier Example: 764824073.
        system_start (int | Unset): Genesis system start time (Unix timestamp in seconds) Example: 1506203091.
        epoch_length (int | Unset): Number of slots in an epoch Example: 432000.
        slot_length (float | Unset): Slot duration in seconds Example: 1.0.
        slots_per_kes_period (int | Unset): Number of slots per KES period Example: 129600.
        max_kes_evolutions (int | Unset): Maximum number of KES key evolutions Example: 62.
        security_param (int | Unset): Security parameter (k) Example: 2160.
        active_slots_coefficient (float | Unset): Active slots coefficient (f) Example: 0.05.
        update_quorum (int | Unset): Number of nodes required to agree on a protocol update Example: 5.
        max_lovelace_supply (str | Unset): Maximum lovelace supply Example: 45000000000000000.
    """

    network_magic: int | Unset = UNSET
    system_start: int | Unset = UNSET
    epoch_length: int | Unset = UNSET
    slot_length: float | Unset = UNSET
    slots_per_kes_period: int | Unset = UNSET
    max_kes_evolutions: int | Unset = UNSET
    security_param: int | Unset = UNSET
    active_slots_coefficient: float | Unset = UNSET
    update_quorum: int | Unset = UNSET
    max_lovelace_supply: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_magic = self.network_magic

        system_start = self.system_start

        epoch_length = self.epoch_length

        slot_length = self.slot_length

        slots_per_kes_period = self.slots_per_kes_period

        max_kes_evolutions = self.max_kes_evolutions

        security_param = self.security_param

        active_slots_coefficient = self.active_slots_coefficient

        update_quorum = self.update_quorum

        max_lovelace_supply = self.max_lovelace_supply

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network_magic is not UNSET:
            field_dict["networkMagic"] = network_magic
        if system_start is not UNSET:
            field_dict["systemStart"] = system_start
        if epoch_length is not UNSET:
            field_dict["epochLength"] = epoch_length
        if slot_length is not UNSET:
            field_dict["slotLength"] = slot_length
        if slots_per_kes_period is not UNSET:
            field_dict["slotsPerKesPeriod"] = slots_per_kes_period
        if max_kes_evolutions is not UNSET:
            field_dict["maxKesEvolutions"] = max_kes_evolutions
        if security_param is not UNSET:
            field_dict["securityParam"] = security_param
        if active_slots_coefficient is not UNSET:
            field_dict["activeSlotsCoefficient"] = active_slots_coefficient
        if update_quorum is not UNSET:
            field_dict["updateQuorum"] = update_quorum
        if max_lovelace_supply is not UNSET:
            field_dict["maxLovelaceSupply"] = max_lovelace_supply

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_magic = d.pop("networkMagic", UNSET)

        system_start = d.pop("systemStart", UNSET)

        epoch_length = d.pop("epochLength", UNSET)

        slot_length = d.pop("slotLength", UNSET)

        slots_per_kes_period = d.pop("slotsPerKesPeriod", UNSET)

        max_kes_evolutions = d.pop("maxKesEvolutions", UNSET)

        security_param = d.pop("securityParam", UNSET)

        active_slots_coefficient = d.pop("activeSlotsCoefficient", UNSET)

        update_quorum = d.pop("updateQuorum", UNSET)

        max_lovelace_supply = d.pop("maxLovelaceSupply", UNSET)

        network_info_dto = cls(
            network_magic=network_magic,
            system_start=system_start,
            epoch_length=epoch_length,
            slot_length=slot_length,
            slots_per_kes_period=slots_per_kes_period,
            max_kes_evolutions=max_kes_evolutions,
            security_param=security_param,
            active_slots_coefficient=active_slots_coefficient,
            update_quorum=update_quorum,
            max_lovelace_supply=max_lovelace_supply,
        )

        network_info_dto.additional_properties = d
        return network_info_dto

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
