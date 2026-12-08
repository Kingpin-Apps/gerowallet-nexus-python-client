from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        dust_address (str | Unset):
        registered (bool | Unset):
        night_balance (str | Unset):
        generation_rate (str | Unset):
        max_capacity (str | Unset):
        current_capacity (str | Unset):
        stakes (list[Stake] | Unset):
        based_on_block_height (int | Unset):
        based_on_block_time (str | Unset):
        settled (bool | Unset):
    """

    dust_address: str | Unset = UNSET
    registered: bool | Unset = UNSET
    night_balance: str | Unset = UNSET
    generation_rate: str | Unset = UNSET
    max_capacity: str | Unset = UNSET
    current_capacity: str | Unset = UNSET
    stakes: list[Stake] | Unset = UNSET
    based_on_block_height: int | Unset = UNSET
    based_on_block_time: str | Unset = UNSET
    settled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dust_address = self.dust_address

        registered = self.registered

        night_balance = self.night_balance

        generation_rate = self.generation_rate

        max_capacity = self.max_capacity

        current_capacity = self.current_capacity

        stakes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.stakes, Unset):
            stakes = []
            for stakes_item_data in self.stakes:
                stakes_item = stakes_item_data.to_dict()
                stakes.append(stakes_item)

        based_on_block_height = self.based_on_block_height

        based_on_block_time = self.based_on_block_time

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
        dust_address = d.pop("dust_address", UNSET)

        registered = d.pop("registered", UNSET)

        night_balance = d.pop("night_balance", UNSET)

        generation_rate = d.pop("generation_rate", UNSET)

        max_capacity = d.pop("max_capacity", UNSET)

        current_capacity = d.pop("current_capacity", UNSET)

        _stakes = d.pop("stakes", UNSET)
        stakes: list[Stake] | Unset = UNSET
        if _stakes is not UNSET:
            stakes = []
            for stakes_item_data in _stakes:
                stakes_item = Stake.from_dict(stakes_item_data)

                stakes.append(stakes_item)

        based_on_block_height = d.pop("based_on_block_height", UNSET)

        based_on_block_time = d.pop("based_on_block_time", UNSET)

        settled = d.pop("settled", UNSET)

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
