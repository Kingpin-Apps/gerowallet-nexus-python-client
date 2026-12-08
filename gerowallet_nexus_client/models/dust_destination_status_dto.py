from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.stake import Stake


T = TypeVar("T", bound="DustDestinationStatusDto")


@_attrs_define
class DustDestinationStatusDto:
    """
    Attributes:
        dust_address (None | str | Unset):
        registered (bool | None | Unset):
        night_balance (None | str | Unset):
        generation_rate (None | str | Unset):
        max_capacity (None | str | Unset):
        current_capacity (None | str | Unset):
        stakes (list[Stake] | None | Unset):
        based_on_block_height (int | None | Unset):
        based_on_block_time (None | str | Unset):
        settled (bool | None | Unset):
    """

    dust_address: None | str | Unset = UNSET
    registered: bool | None | Unset = UNSET
    night_balance: None | str | Unset = UNSET
    generation_rate: None | str | Unset = UNSET
    max_capacity: None | str | Unset = UNSET
    current_capacity: None | str | Unset = UNSET
    stakes: list[Stake] | None | Unset = UNSET
    based_on_block_height: int | None | Unset = UNSET
    based_on_block_time: None | str | Unset = UNSET
    settled: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        stakes: list[dict[str, Any]] | None | Unset
        if isinstance(self.stakes, Unset):
            stakes = UNSET
        elif isinstance(self.stakes, list):
            stakes = []
            for stakes_type_0_item_data in self.stakes:
                stakes_type_0_item = stakes_type_0_item_data.to_dict()
                stakes.append(stakes_type_0_item)

        else:
            stakes = self.stakes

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
        if stakes is not UNSET:
            field_dict["stakes"] = stakes
        if based_on_block_height is not UNSET:
            field_dict["based_on_block_height"] = based_on_block_height
        if based_on_block_time is not UNSET:
            field_dict["based_on_block_time"] = based_on_block_time
        if settled is not UNSET:
            field_dict["settled"] = settled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.stake import Stake

        d = dict(src_dict)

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

        def _parse_stakes(data: object) -> list[Stake] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stakes_type_0 = []
                _stakes_type_0 = data
                for stakes_type_0_item_data in _stakes_type_0:
                    stakes_type_0_item = Stake.from_dict(stakes_type_0_item_data)

                    stakes_type_0.append(stakes_type_0_item)

                return stakes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Stake] | None | Unset, data)

        stakes = _parse_stakes(d.pop("stakes", UNSET))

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

        dust_destination_status_dto = cls(
            dust_address=dust_address,
            registered=registered,
            night_balance=night_balance,
            generation_rate=generation_rate,
            max_capacity=max_capacity,
            current_capacity=current_capacity,
            stakes=stakes,
            based_on_block_height=based_on_block_height,
            based_on_block_time=based_on_block_time,
            settled=settled,
        )

        dust_destination_status_dto.additional_properties = d
        return dust_destination_status_dto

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
