from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Stats")


@_attrs_define
class Stats:
    """Funded / spent counters for an address

    Attributes:
        tx_count (int | Unset): Number of transactions touching this address
        funded_txo_count (int | Unset): Number of funding outputs
        funded_txo_sum (int | Unset): Total satoshis ever received
        spent_txo_count (int | Unset): Number of spent outputs
        spent_txo_sum (int | Unset): Total satoshis ever spent
    """

    tx_count: int | Unset = UNSET
    funded_txo_count: int | Unset = UNSET
    funded_txo_sum: int | Unset = UNSET
    spent_txo_count: int | Unset = UNSET
    spent_txo_sum: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_count = self.tx_count

        funded_txo_count = self.funded_txo_count

        funded_txo_sum = self.funded_txo_sum

        spent_txo_count = self.spent_txo_count

        spent_txo_sum = self.spent_txo_sum

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_count is not UNSET:
            field_dict["txCount"] = tx_count
        if funded_txo_count is not UNSET:
            field_dict["fundedTxoCount"] = funded_txo_count
        if funded_txo_sum is not UNSET:
            field_dict["fundedTxoSum"] = funded_txo_sum
        if spent_txo_count is not UNSET:
            field_dict["spentTxoCount"] = spent_txo_count
        if spent_txo_sum is not UNSET:
            field_dict["spentTxoSum"] = spent_txo_sum

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_count = d.pop("txCount", UNSET)

        funded_txo_count = d.pop("fundedTxoCount", UNSET)

        funded_txo_sum = d.pop("fundedTxoSum", UNSET)

        spent_txo_count = d.pop("spentTxoCount", UNSET)

        spent_txo_sum = d.pop("spentTxoSum", UNSET)

        stats = cls(
            tx_count=tx_count,
            funded_txo_count=funded_txo_count,
            funded_txo_sum=funded_txo_sum,
            spent_txo_count=spent_txo_count,
            spent_txo_sum=spent_txo_sum,
        )

        stats.additional_properties = d
        return stats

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
