from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Stats")


@_attrs_define
class Stats:
    """Funded / spent counters for an address

    Attributes:
        tx_count (int | None | Unset): Number of transactions touching this address
        funded_txo_count (int | None | Unset): Number of funding outputs
        funded_txo_sum (int | None | Unset): Total satoshis ever received
        spent_txo_count (int | None | Unset): Number of spent outputs
        spent_txo_sum (int | None | Unset): Total satoshis ever spent
    """

    tx_count: int | None | Unset = UNSET
    funded_txo_count: int | None | Unset = UNSET
    funded_txo_sum: int | None | Unset = UNSET
    spent_txo_count: int | None | Unset = UNSET
    spent_txo_sum: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_count: int | None | Unset
        if isinstance(self.tx_count, Unset):
            tx_count = UNSET
        else:
            tx_count = self.tx_count

        funded_txo_count: int | None | Unset
        if isinstance(self.funded_txo_count, Unset):
            funded_txo_count = UNSET
        else:
            funded_txo_count = self.funded_txo_count

        funded_txo_sum: int | None | Unset
        if isinstance(self.funded_txo_sum, Unset):
            funded_txo_sum = UNSET
        else:
            funded_txo_sum = self.funded_txo_sum

        spent_txo_count: int | None | Unset
        if isinstance(self.spent_txo_count, Unset):
            spent_txo_count = UNSET
        else:
            spent_txo_count = self.spent_txo_count

        spent_txo_sum: int | None | Unset
        if isinstance(self.spent_txo_sum, Unset):
            spent_txo_sum = UNSET
        else:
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

        def _parse_tx_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_count = _parse_tx_count(d.pop("txCount", UNSET))

        def _parse_funded_txo_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        funded_txo_count = _parse_funded_txo_count(d.pop("fundedTxoCount", UNSET))

        def _parse_funded_txo_sum(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        funded_txo_sum = _parse_funded_txo_sum(d.pop("fundedTxoSum", UNSET))

        def _parse_spent_txo_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spent_txo_count = _parse_spent_txo_count(d.pop("spentTxoCount", UNSET))

        def _parse_spent_txo_sum(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spent_txo_sum = _parse_spent_txo_sum(d.pop("spentTxoSum", UNSET))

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
