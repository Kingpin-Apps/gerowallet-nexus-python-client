from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SidecarDustAccountStateResponse")


@_attrs_define
class SidecarDustAccountStateResponse:
    """
    Attributes:
        dust_balance (None | str | Unset):
        dust_generating (None | str | Unset):
        dust_cap (None | str | Unset):
        night_registered (None | str | Unset):
        dust_registration_status (None | str | Unset):
        dust_generation_status (None | str | Unset):
        dust_time_remaining_seconds (int | None | Unset):
        based_on_block_height (int | None | Unset):
        based_on_block_time (None | str | Unset):
        settled (bool | None | Unset):
    """

    dust_balance: None | str | Unset = UNSET
    dust_generating: None | str | Unset = UNSET
    dust_cap: None | str | Unset = UNSET
    night_registered: None | str | Unset = UNSET
    dust_registration_status: None | str | Unset = UNSET
    dust_generation_status: None | str | Unset = UNSET
    dust_time_remaining_seconds: int | None | Unset = UNSET
    based_on_block_height: int | None | Unset = UNSET
    based_on_block_time: None | str | Unset = UNSET
    settled: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dust_balance: None | str | Unset
        if isinstance(self.dust_balance, Unset):
            dust_balance = UNSET
        else:
            dust_balance = self.dust_balance

        dust_generating: None | str | Unset
        if isinstance(self.dust_generating, Unset):
            dust_generating = UNSET
        else:
            dust_generating = self.dust_generating

        dust_cap: None | str | Unset
        if isinstance(self.dust_cap, Unset):
            dust_cap = UNSET
        else:
            dust_cap = self.dust_cap

        night_registered: None | str | Unset
        if isinstance(self.night_registered, Unset):
            night_registered = UNSET
        else:
            night_registered = self.night_registered

        dust_registration_status: None | str | Unset
        if isinstance(self.dust_registration_status, Unset):
            dust_registration_status = UNSET
        else:
            dust_registration_status = self.dust_registration_status

        dust_generation_status: None | str | Unset
        if isinstance(self.dust_generation_status, Unset):
            dust_generation_status = UNSET
        else:
            dust_generation_status = self.dust_generation_status

        dust_time_remaining_seconds: int | None | Unset
        if isinstance(self.dust_time_remaining_seconds, Unset):
            dust_time_remaining_seconds = UNSET
        else:
            dust_time_remaining_seconds = self.dust_time_remaining_seconds

        based_on_block_height: int | None | Unset
        if isinstance(self.based_on_block_height, Unset):
            based_on_block_height = UNSET
        else:
            based_on_block_height = self.based_on_block_height

        based_on_block_time: None | str | Unset
        if isinstance(self.based_on_block_time, Unset):
            based_on_block_time = UNSET
        else:
            based_on_block_time = self.based_on_block_time

        settled: bool | None | Unset
        if isinstance(self.settled, Unset):
            settled = UNSET
        else:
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

        def _parse_dust_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dust_balance = _parse_dust_balance(d.pop("dust_balance", UNSET))

        def _parse_dust_generating(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dust_generating = _parse_dust_generating(d.pop("dust_generating", UNSET))

        def _parse_dust_cap(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dust_cap = _parse_dust_cap(d.pop("dust_cap", UNSET))

        def _parse_night_registered(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        night_registered = _parse_night_registered(d.pop("night_registered", UNSET))

        def _parse_dust_registration_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dust_registration_status = _parse_dust_registration_status(d.pop("dust_registration_status", UNSET))

        def _parse_dust_generation_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dust_generation_status = _parse_dust_generation_status(d.pop("dust_generation_status", UNSET))

        def _parse_dust_time_remaining_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dust_time_remaining_seconds = _parse_dust_time_remaining_seconds(d.pop("dust_time_remaining_seconds", UNSET))

        def _parse_based_on_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        based_on_block_height = _parse_based_on_block_height(d.pop("based_on_block_height", UNSET))

        def _parse_based_on_block_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        based_on_block_time = _parse_based_on_block_time(d.pop("based_on_block_time", UNSET))

        def _parse_settled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        settled = _parse_settled(d.pop("settled", UNSET))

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
