from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTaxFlow")


@_attrs_define
class MarketDataTaxFlow:
    """
    Attributes:
        tx_hash (str | Unset):
        block_time (int | Unset):
        unit (str | Unset):
        net_amount (str | Unset):
    """

    tx_hash: str | Unset = UNSET
    block_time: int | Unset = UNSET
    unit: str | Unset = UNSET
    net_amount: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        block_time = self.block_time

        unit = self.unit

        net_amount = self.net_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if unit is not UNSET:
            field_dict["unit"] = unit
        if net_amount is not UNSET:
            field_dict["netAmount"] = net_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        block_time = d.pop("blockTime", UNSET)

        unit = d.pop("unit", UNSET)

        net_amount = d.pop("netAmount", UNSET)

        market_data_tax_flow = cls(
            tx_hash=tx_hash,
            block_time=block_time,
            unit=unit,
            net_amount=net_amount,
        )

        market_data_tax_flow.additional_properties = d
        return market_data_tax_flow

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
