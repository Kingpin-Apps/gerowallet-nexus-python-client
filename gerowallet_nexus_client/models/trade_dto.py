from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TradeDto")


@_attrs_define
class TradeDto:
    """
    Attributes:
        tx_hash (None | str | Unset):
        block (int | None | Unset):
        timestamp (None | str | Unset):
        token_a (None | str | Unset):
        amount_a (None | str | Unset):
        token_b (None | str | Unset):
        amount_b (None | str | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    block: int | None | Unset = UNSET
    timestamp: None | str | Unset = UNSET
    token_a: None | str | Unset = UNSET
    amount_a: None | str | Unset = UNSET
    token_b: None | str | Unset = UNSET
    amount_b: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        block: int | None | Unset
        if isinstance(self.block, Unset):
            block = UNSET
        else:
            block = self.block

        timestamp: None | str | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = self.timestamp

        token_a: None | str | Unset
        if isinstance(self.token_a, Unset):
            token_a = UNSET
        else:
            token_a = self.token_a

        amount_a: None | str | Unset
        if isinstance(self.amount_a, Unset):
            amount_a = UNSET
        else:
            amount_a = self.amount_a

        token_b: None | str | Unset
        if isinstance(self.token_b, Unset):
            token_b = UNSET
        else:
            token_b = self.token_b

        amount_b: None | str | Unset
        if isinstance(self.amount_b, Unset):
            amount_b = UNSET
        else:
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

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_block(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block = _parse_block(d.pop("block", UNSET))

        def _parse_timestamp(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_token_a(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_a = _parse_token_a(d.pop("tokenA", UNSET))

        def _parse_amount_a(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_a = _parse_amount_a(d.pop("amountA", UNSET))

        def _parse_token_b(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_b = _parse_token_b(d.pop("tokenB", UNSET))

        def _parse_amount_b(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_b = _parse_amount_b(d.pop("amountB", UNSET))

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
