from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaStakeInfoDto")


@_attrs_define
class SolanaStakeInfoDto:
    """
    Attributes:
        epoch (int | Unset): Current epoch
        slot_index (int | Unset): Slot within the epoch
        slots_in_epoch (int | Unset): Slots in this epoch
        minimum_delegation (str | Unset): Smallest delegation the stake program accepts, lamports, decimal string
        rent_exempt_reserve (str | Unset): Rent-exempt minimum of a 200-byte stake account, lamports, decimal string
    """

    epoch: int | Unset = UNSET
    slot_index: int | Unset = UNSET
    slots_in_epoch: int | Unset = UNSET
    minimum_delegation: str | Unset = UNSET
    rent_exempt_reserve: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        slot_index = self.slot_index

        slots_in_epoch = self.slots_in_epoch

        minimum_delegation = self.minimum_delegation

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
        epoch = d.pop("epoch", UNSET)

        slot_index = d.pop("slotIndex", UNSET)

        slots_in_epoch = d.pop("slotsInEpoch", UNSET)

        minimum_delegation = d.pop("minimumDelegation", UNSET)

        rent_exempt_reserve = d.pop("rentExemptReserve", UNSET)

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
