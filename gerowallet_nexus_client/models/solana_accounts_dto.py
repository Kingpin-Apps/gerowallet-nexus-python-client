from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.solana_account_dto import SolanaAccountDto


T = TypeVar("T", bound="SolanaAccountsDto")


@_attrs_define
class SolanaAccountsDto:
    """Accounts read together at one slot (commitment: confirmed), in the order requested

    Attributes:
        slot (int | Unset): Slot the accounts were read at Example: 312345678.
        accounts (list[SolanaAccountDto] | Unset):
    """

    slot: int | Unset = UNSET
    accounts: list[SolanaAccountDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slot = self.slot

        accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.accounts, Unset):
            accounts = []
            for accounts_item_data in self.accounts:
                accounts_item = accounts_item_data.to_dict()
                accounts.append(accounts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slot is not UNSET:
            field_dict["slot"] = slot
        if accounts is not UNSET:
            field_dict["accounts"] = accounts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.solana_account_dto import SolanaAccountDto

        d = dict(src_dict)
        slot = d.pop("slot", UNSET)

        _accounts = d.pop("accounts", UNSET)
        accounts: list[SolanaAccountDto] | Unset = UNSET
        if _accounts is not UNSET:
            accounts = []
            for accounts_item_data in _accounts:
                accounts_item = SolanaAccountDto.from_dict(accounts_item_data)

                accounts.append(accounts_item)

        solana_accounts_dto = cls(
            slot=slot,
            accounts=accounts,
        )

        solana_accounts_dto.additional_properties = d
        return solana_accounts_dto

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
