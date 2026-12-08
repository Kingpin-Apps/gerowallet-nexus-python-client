from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Account")


@_attrs_define
class Account:
    """
    Attributes:
        balance (str | Unset):
        nonce (str | Unset):
        block_number (int | Unset):
        block_hash (str | Unset):
    """

    balance: str | Unset = UNSET
    nonce: str | Unset = UNSET
    block_number: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balance = self.balance

        nonce = self.nonce

        block_number = self.block_number

        block_hash = self.block_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if balance is not UNSET:
            field_dict["balance"] = balance
        if nonce is not UNSET:
            field_dict["nonce"] = nonce
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        balance = d.pop("balance", UNSET)

        nonce = d.pop("nonce", UNSET)

        block_number = d.pop("blockNumber", UNSET)

        block_hash = d.pop("blockHash", UNSET)

        account = cls(
            balance=balance,
            nonce=nonce,
            block_number=block_number,
            block_hash=block_hash,
        )

        account.additional_properties = d
        return account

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
