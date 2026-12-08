from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SidecarDustAccountStateResponse")


@_attrs_define
class SidecarDustAccountStateResponse:
    """
    Attributes:
        dust_balance (str | Unset):
        dust_generating (str | Unset):
        dust_cap (str | Unset):
        night_registered (str | Unset):
        dust_registration_status (str | Unset):
        dust_generation_status (str | Unset):
        dust_time_remaining_seconds (int | Unset):
        based_on_block_height (int | Unset):
        based_on_block_time (str | Unset):
        settled (bool | Unset):
    """

    dust_balance: str | Unset = UNSET
    dust_generating: str | Unset = UNSET
    dust_cap: str | Unset = UNSET
    night_registered: str | Unset = UNSET
    dust_registration_status: str | Unset = UNSET
    dust_generation_status: str | Unset = UNSET
    dust_time_remaining_seconds: int | Unset = UNSET
    based_on_block_height: int | Unset = UNSET
    based_on_block_time: str | Unset = UNSET
    settled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dust_balance = self.dust_balance

        dust_generating = self.dust_generating

        dust_cap = self.dust_cap

        night_registered = self.night_registered

        dust_registration_status = self.dust_registration_status

        dust_generation_status = self.dust_generation_status

        dust_time_remaining_seconds = self.dust_time_remaining_seconds

        based_on_block_height = self.based_on_block_height

        based_on_block_time = self.based_on_block_time

        settled = self.settled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dust_balance is not UNSET:
            field_dict["dust_balance"] = dust_balance
        if dust_generating is not UNSET:
            field_dict["dust_generating"] = dust_generating
        if dust_cap is not UNSET:
            field_dict["dust_cap"] = dust_cap
        if night_registered is not UNSET:
            field_dict["night_registered"] = night_registered
        if dust_registration_status is not UNSET:
            field_dict["dust_registration_status"] = dust_registration_status
        if dust_generation_status is not UNSET:
            field_dict["dust_generation_status"] = dust_generation_status
        if dust_time_remaining_seconds is not UNSET:
            field_dict["dust_time_remaining_seconds"] = dust_time_remaining_seconds
        if based_on_block_height is not UNSET:
            field_dict["based_on_block_height"] = based_on_block_height
        if based_on_block_time is not UNSET:
            field_dict["based_on_block_time"] = based_on_block_time
        if settled is not UNSET:
            field_dict["settled"] = settled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dust_balance = d.pop("dust_balance", UNSET)

        dust_generating = d.pop("dust_generating", UNSET)

        dust_cap = d.pop("dust_cap", UNSET)

        night_registered = d.pop("night_registered", UNSET)

        dust_registration_status = d.pop("dust_registration_status", UNSET)

        dust_generation_status = d.pop("dust_generation_status", UNSET)

        dust_time_remaining_seconds = d.pop("dust_time_remaining_seconds", UNSET)

        based_on_block_height = d.pop("based_on_block_height", UNSET)

        based_on_block_time = d.pop("based_on_block_time", UNSET)

        settled = d.pop("settled", UNSET)

        sidecar_dust_account_state_response = cls(
            dust_balance=dust_balance,
            dust_generating=dust_generating,
            dust_cap=dust_cap,
            night_registered=night_registered,
            dust_registration_status=dust_registration_status,
            dust_generation_status=dust_generation_status,
            dust_time_remaining_seconds=dust_time_remaining_seconds,
            based_on_block_height=based_on_block_height,
            based_on_block_time=based_on_block_time,
            settled=settled,
        )

        sidecar_dust_account_state_response.additional_properties = d
        return sidecar_dust_account_state_response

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
