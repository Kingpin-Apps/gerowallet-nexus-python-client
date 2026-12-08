from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaStakeInfoDto")


@_attrs_define
class SolanaStakeInfoDto:
    """
    Attributes:
        epoch (int | None | Unset): Current epoch
        slot_index (int | None | Unset): Slot within the epoch
        slots_in_epoch (int | None | Unset): Slots in this epoch
        minimum_delegation (None | str | Unset): Smallest delegation the stake program accepts, lamports, decimal string
        rent_exempt_reserve (None | str | Unset): Rent-exempt minimum of a 200-byte stake account, lamports, decimal
            string
    """

    epoch: int | None | Unset = UNSET
    slot_index: int | None | Unset = UNSET
    slots_in_epoch: int | None | Unset = UNSET
    minimum_delegation: None | str | Unset = UNSET
    rent_exempt_reserve: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        slot_index: int | None | Unset
        if isinstance(self.slot_index, Unset):
            slot_index = UNSET
        else:
            slot_index = self.slot_index

        slots_in_epoch: int | None | Unset
        if isinstance(self.slots_in_epoch, Unset):
            slots_in_epoch = UNSET
        else:
            slots_in_epoch = self.slots_in_epoch

        minimum_delegation: None | str | Unset
        if isinstance(self.minimum_delegation, Unset):
            minimum_delegation = UNSET
        else:
            minimum_delegation = self.minimum_delegation

        rent_exempt_reserve: None | str | Unset
        if isinstance(self.rent_exempt_reserve, Unset):
            rent_exempt_reserve = UNSET
        else:
            rent_exempt_reserve = self.rent_exempt_reserve

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if slot_index is not UNSET:
            field_dict["slotIndex"] = slot_index
        if slots_in_epoch is not UNSET:
            field_dict["slotsInEpoch"] = slots_in_epoch
        if minimum_delegation is not UNSET:
            field_dict["minimumDelegation"] = minimum_delegation
        if rent_exempt_reserve is not UNSET:
            field_dict["rentExemptReserve"] = rent_exempt_reserve

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_slot_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot_index = _parse_slot_index(d.pop("slotIndex", UNSET))

        def _parse_slots_in_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slots_in_epoch = _parse_slots_in_epoch(d.pop("slotsInEpoch", UNSET))

        def _parse_minimum_delegation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        minimum_delegation = _parse_minimum_delegation(d.pop("minimumDelegation", UNSET))

        def _parse_rent_exempt_reserve(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rent_exempt_reserve = _parse_rent_exempt_reserve(d.pop("rentExemptReserve", UNSET))

        solana_stake_info_dto = cls(
            epoch=epoch,
            slot_index=slot_index,
            slots_in_epoch=slots_in_epoch,
            minimum_delegation=minimum_delegation,
            rent_exempt_reserve=rent_exempt_reserve,
        )

        solana_stake_info_dto.additional_properties = d
        return solana_stake_info_dto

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
