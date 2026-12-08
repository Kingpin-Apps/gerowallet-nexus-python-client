from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkInfoDto")


@_attrs_define
class NetworkInfoDto:
    """Static network / genesis parameters for a blockchain network

    Attributes:
        network_magic (int | None | Unset): Network magic identifier Example: 764824073.
        system_start (int | None | Unset): Genesis system start time (Unix timestamp in seconds) Example: 1506203091.
        epoch_length (int | None | Unset): Number of slots in an epoch Example: 432000.
        slot_length (float | None | Unset): Slot duration in seconds Example: 1.0.
        slots_per_kes_period (int | None | Unset): Number of slots per KES period Example: 129600.
        max_kes_evolutions (int | None | Unset): Maximum number of KES key evolutions Example: 62.
        security_param (int | None | Unset): Security parameter (k) Example: 2160.
        active_slots_coefficient (float | None | Unset): Active slots coefficient (f) Example: 0.05.
        update_quorum (int | None | Unset): Number of nodes required to agree on a protocol update Example: 5.
        max_lovelace_supply (None | str | Unset): Maximum lovelace supply Example: 45000000000000000.
    """

    network_magic: int | None | Unset = UNSET
    system_start: int | None | Unset = UNSET
    epoch_length: int | None | Unset = UNSET
    slot_length: float | None | Unset = UNSET
    slots_per_kes_period: int | None | Unset = UNSET
    max_kes_evolutions: int | None | Unset = UNSET
    security_param: int | None | Unset = UNSET
    active_slots_coefficient: float | None | Unset = UNSET
    update_quorum: int | None | Unset = UNSET
    max_lovelace_supply: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_magic: int | None | Unset
        if isinstance(self.network_magic, Unset):
            network_magic = UNSET
        else:
            network_magic = self.network_magic

        system_start: int | None | Unset
        if isinstance(self.system_start, Unset):
            system_start = UNSET
        else:
            system_start = self.system_start

        epoch_length: int | None | Unset
        if isinstance(self.epoch_length, Unset):
            epoch_length = UNSET
        else:
            epoch_length = self.epoch_length

        slot_length: float | None | Unset
        if isinstance(self.slot_length, Unset):
            slot_length = UNSET
        else:
            slot_length = self.slot_length

        slots_per_kes_period: int | None | Unset
        if isinstance(self.slots_per_kes_period, Unset):
            slots_per_kes_period = UNSET
        else:
            slots_per_kes_period = self.slots_per_kes_period

        max_kes_evolutions: int | None | Unset
        if isinstance(self.max_kes_evolutions, Unset):
            max_kes_evolutions = UNSET
        else:
            max_kes_evolutions = self.max_kes_evolutions

        security_param: int | None | Unset
        if isinstance(self.security_param, Unset):
            security_param = UNSET
        else:
            security_param = self.security_param

        active_slots_coefficient: float | None | Unset
        if isinstance(self.active_slots_coefficient, Unset):
            active_slots_coefficient = UNSET
        else:
            active_slots_coefficient = self.active_slots_coefficient

        update_quorum: int | None | Unset
        if isinstance(self.update_quorum, Unset):
            update_quorum = UNSET
        else:
            update_quorum = self.update_quorum

        max_lovelace_supply: None | str | Unset
        if isinstance(self.max_lovelace_supply, Unset):
            max_lovelace_supply = UNSET
        else:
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

        def _parse_network_magic(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        network_magic = _parse_network_magic(d.pop("networkMagic", UNSET))

        def _parse_system_start(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        system_start = _parse_system_start(d.pop("systemStart", UNSET))

        def _parse_epoch_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch_length = _parse_epoch_length(d.pop("epochLength", UNSET))

        def _parse_slot_length(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        slot_length = _parse_slot_length(d.pop("slotLength", UNSET))

        def _parse_slots_per_kes_period(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slots_per_kes_period = _parse_slots_per_kes_period(d.pop("slotsPerKesPeriod", UNSET))

        def _parse_max_kes_evolutions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_kes_evolutions = _parse_max_kes_evolutions(d.pop("maxKesEvolutions", UNSET))

        def _parse_security_param(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        security_param = _parse_security_param(d.pop("securityParam", UNSET))

        def _parse_active_slots_coefficient(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        active_slots_coefficient = _parse_active_slots_coefficient(d.pop("activeSlotsCoefficient", UNSET))

        def _parse_update_quorum(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        update_quorum = _parse_update_quorum(d.pop("updateQuorum", UNSET))

        def _parse_max_lovelace_supply(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_lovelace_supply = _parse_max_lovelace_supply(d.pop("maxLovelaceSupply", UNSET))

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
