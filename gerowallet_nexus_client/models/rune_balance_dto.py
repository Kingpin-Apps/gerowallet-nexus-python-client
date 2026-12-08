from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RuneBalanceDto")


@_attrs_define
class RuneBalanceDto:
    """
    Attributes:
        rune_id (str | Unset):
        name (str | Unset):
        amount (int | Unset):
        divisibility (int | Unset):
        symbol (str | Unset):
    """

    rune_id: str | Unset = UNSET
    name: str | Unset = UNSET
    amount: int | Unset = UNSET
    divisibility: int | Unset = UNSET
    symbol: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rune_id = self.rune_id

        name = self.name

        amount = self.amount

        divisibility = self.divisibility

        symbol = self.symbol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rune_id is not UNSET:
            field_dict["runeId"] = rune_id
        if name is not UNSET:
            field_dict["name"] = name
        if amount is not UNSET:
            field_dict["amount"] = amount
        if divisibility is not UNSET:
            field_dict["divisibility"] = divisibility
        if symbol is not UNSET:
            field_dict["symbol"] = symbol

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rune_id = d.pop("runeId", UNSET)

        name = d.pop("name", UNSET)

        amount = d.pop("amount", UNSET)

        divisibility = d.pop("divisibility", UNSET)

        symbol = d.pop("symbol", UNSET)

        rune_balance_dto = cls(
            rune_id=rune_id,
            name=name,
            amount=amount,
            divisibility=divisibility,
            symbol=symbol,
        )

        rune_balance_dto.additional_properties = d
        return rune_balance_dto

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
