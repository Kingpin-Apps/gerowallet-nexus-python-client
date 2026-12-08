from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaBalanceDto")


@_attrs_define
class SolanaBalanceDto:
    """Native SOL balance of an address (commitment: confirmed)

    Attributes:
        address (str | Unset): Base58 address Example: 9WzDXwBbmkg8ZTbNMqUxvQRAyrZzDsGYdLVL9zYtAWWM.
        lamports (int | Unset): Balance in lamports (1 SOL = 1,000,000,000 lamports) Example: 1500000000.
        slot (int | Unset): Slot the balance was read at Example: 312345678.
    """

    address: str | Unset = UNSET
    lamports: int | Unset = UNSET
    slot: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        lamports = self.lamports

        slot = self.slot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if lamports is not UNSET:
            field_dict["lamports"] = lamports
        if slot is not UNSET:
            field_dict["slot"] = slot

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address = d.pop("address", UNSET)

        lamports = d.pop("lamports", UNSET)

        slot = d.pop("slot", UNSET)

        solana_balance_dto = cls(
            address=address,
            lamports=lamports,
            slot=slot,
        )

        solana_balance_dto.additional_properties = d
        return solana_balance_dto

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
