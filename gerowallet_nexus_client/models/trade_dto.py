from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TradeDto")


@_attrs_define
class TradeDto:
    """
    Attributes:
        tx_hash (str | Unset):
        block (int | Unset):
        timestamp (str | Unset):
        token_a (str | Unset):
        amount_a (str | Unset):
        token_b (str | Unset):
        amount_b (str | Unset):
    """

    tx_hash: str | Unset = UNSET
    block: int | Unset = UNSET
    timestamp: str | Unset = UNSET
    token_a: str | Unset = UNSET
    amount_a: str | Unset = UNSET
    token_b: str | Unset = UNSET
    amount_b: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        block = self.block

        timestamp = self.timestamp

        token_a = self.token_a

        amount_a = self.amount_a

        token_b = self.token_b

        amount_b = self.amount_b

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if block is not UNSET:
            field_dict["block"] = block
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if token_a is not UNSET:
            field_dict["tokenA"] = token_a
        if amount_a is not UNSET:
            field_dict["amountA"] = amount_a
        if token_b is not UNSET:
            field_dict["tokenB"] = token_b
        if amount_b is not UNSET:
            field_dict["amountB"] = amount_b

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        block = d.pop("block", UNSET)

        timestamp = d.pop("timestamp", UNSET)

        token_a = d.pop("tokenA", UNSET)

        amount_a = d.pop("amountA", UNSET)

        token_b = d.pop("tokenB", UNSET)

        amount_b = d.pop("amountB", UNSET)

        trade_dto = cls(
            tx_hash=tx_hash,
            block=block,
            timestamp=timestamp,
            token_a=token_a,
            amount_a=amount_a,
            token_b=token_b,
            amount_b=amount_b,
        )

        trade_dto.additional_properties = d
        return trade_dto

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
