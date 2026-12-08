from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenBalance")


@_attrs_define
class TokenBalance:
    """
    Attributes:
        contract (str | Unset):
        balance (str | Unset):
        symbol (str | Unset):
        name (str | Unset):
        decimals (int | Unset):
        logo (str | Unset):
    """

    contract: str | Unset = UNSET
    balance: str | Unset = UNSET
    symbol: str | Unset = UNSET
    name: str | Unset = UNSET
    decimals: int | Unset = UNSET
    logo: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract = self.contract

        balance = self.balance

        symbol = self.symbol

        name = self.name

        decimals = self.decimals

        logo = self.logo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contract is not UNSET:
            field_dict["contract"] = contract
        if balance is not UNSET:
            field_dict["balance"] = balance
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if name is not UNSET:
            field_dict["name"] = name
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if logo is not UNSET:
            field_dict["logo"] = logo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contract = d.pop("contract", UNSET)

        balance = d.pop("balance", UNSET)

        symbol = d.pop("symbol", UNSET)

        name = d.pop("name", UNSET)

        decimals = d.pop("decimals", UNSET)

        logo = d.pop("logo", UNSET)

        token_balance = cls(
            contract=contract,
            balance=balance,
            symbol=symbol,
            name=name,
            decimals=decimals,
            logo=logo,
        )

        token_balance.additional_properties = d
        return token_balance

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
