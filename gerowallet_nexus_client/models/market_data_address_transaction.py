from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataAddressTransaction")


@_attrs_define
class MarketDataAddressTransaction:
    """
    Attributes:
        tx_hash (str | Unset):
        block_height (int | Unset):
        block_number (int | Unset):
        block_time (int | Unset):
    """

    tx_hash: str | Unset = UNSET
    block_height: int | Unset = UNSET
    block_number: int | Unset = UNSET
    block_time: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        block_height = self.block_height

        block_number = self.block_number

        block_time = self.block_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if block_height is not UNSET:
            field_dict["block_height"] = block_height
        if block_number is not UNSET:
            field_dict["block_number"] = block_number
        if block_time is not UNSET:
            field_dict["block_time"] = block_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        block_height = d.pop("block_height", UNSET)

        block_number = d.pop("block_number", UNSET)

        block_time = d.pop("block_time", UNSET)

        market_data_address_transaction = cls(
            tx_hash=tx_hash,
            block_height=block_height,
            block_number=block_number,
            block_time=block_time,
        )

        market_data_address_transaction.additional_properties = d
        return market_data_address_transaction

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
