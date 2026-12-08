from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTaxOrderOutput")


@_attrs_define
class MarketDataTaxOrderOutput:
    """
    Attributes:
        tx_hash (str | Unset):
        output_index (int | Unset):
        dex (str | Unset):
        status (str | Unset):
        block_time (int | Unset):
    """

    tx_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    dex: str | Unset = UNSET
    status: str | Unset = UNSET
    block_time: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        output_index = self.output_index

        dex = self.dex

        status = self.status

        block_time = self.block_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if output_index is not UNSET:
            field_dict["outputIndex"] = output_index
        if dex is not UNSET:
            field_dict["dex"] = dex
        if status is not UNSET:
            field_dict["status"] = status
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        output_index = d.pop("outputIndex", UNSET)

        dex = d.pop("dex", UNSET)

        status = d.pop("status", UNSET)

        block_time = d.pop("blockTime", UNSET)

        market_data_tax_order_output = cls(
            tx_hash=tx_hash,
            output_index=output_index,
            dex=dex,
            status=status,
            block_time=block_time,
        )

        market_data_tax_order_output.additional_properties = d
        return market_data_tax_order_output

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
