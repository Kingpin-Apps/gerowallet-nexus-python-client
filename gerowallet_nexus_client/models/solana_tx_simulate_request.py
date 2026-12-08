from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaTxSimulateRequest")


@_attrs_define
class SolanaTxSimulateRequest:
    """
    Attributes:
        transaction (str): Wire-format transaction, base64 (at most 1232 bytes decoded). Signatures are not checked, so
            an unsigned transaction (zeroed signatures) simulates too
        accounts (list[str] | Unset): Accounts to report before and after the simulation, at most 32
    """

    transaction: str
    accounts: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        transaction = self.transaction

        accounts: list[str] | Unset = UNSET
        if not isinstance(self.accounts, Unset):
            accounts = self.accounts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "transaction": transaction,
            }
        )
        if accounts is not UNSET:
            field_dict["accounts"] = accounts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        transaction = d.pop("transaction")

        accounts = cast(list[str], d.pop("accounts", UNSET))

        solana_tx_simulate_request = cls(
            transaction=transaction,
            accounts=accounts,
        )

        solana_tx_simulate_request.additional_properties = d
        return solana_tx_simulate_request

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
