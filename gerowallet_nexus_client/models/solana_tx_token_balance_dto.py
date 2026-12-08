from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaTxTokenBalanceDto")


@_attrs_define
class SolanaTxTokenBalanceDto:
    """Token balance of one account before or after a transaction

    Attributes:
        account_index (int | None | Unset): Index into accountKeys
        mint (None | str | Unset):
        owner (None | str | Unset):
        program_id (None | str | Unset):
        amount (None | str | Unset): Raw amount in base units, as a decimal string (u64)
        decimals (int | None | Unset):
    """

    account_index: int | None | Unset = UNSET
    mint: None | str | Unset = UNSET
    owner: None | str | Unset = UNSET
    program_id: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    decimals: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_index: int | None | Unset
        if isinstance(self.account_index, Unset):
            account_index = UNSET
        else:
            account_index = self.account_index

        mint: None | str | Unset
        if isinstance(self.mint, Unset):
            mint = UNSET
        else:
            mint = self.mint

        owner: None | str | Unset
        if isinstance(self.owner, Unset):
            owner = UNSET
        else:
            owner = self.owner

        program_id: None | str | Unset
        if isinstance(self.program_id, Unset):
            program_id = UNSET
        else:
            program_id = self.program_id

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        decimals: int | None | Unset
        if isinstance(self.decimals, Unset):
            decimals = UNSET
        else:
            decimals = self.decimals

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_index is not UNSET:
            field_dict["accountIndex"] = account_index
        if mint is not UNSET:
            field_dict["mint"] = mint
        if owner is not UNSET:
            field_dict["owner"] = owner
        if program_id is not UNSET:
            field_dict["programId"] = program_id
        if amount is not UNSET:
            field_dict["amount"] = amount
        if decimals is not UNSET:
            field_dict["decimals"] = decimals

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_account_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        account_index = _parse_account_index(d.pop("accountIndex", UNSET))

        def _parse_mint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mint = _parse_mint(d.pop("mint", UNSET))

        def _parse_owner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner = _parse_owner(d.pop("owner", UNSET))

        def _parse_program_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        program_id = _parse_program_id(d.pop("programId", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decimals = _parse_decimals(d.pop("decimals", UNSET))

        solana_tx_token_balance_dto = cls(
            account_index=account_index,
            mint=mint,
            owner=owner,
            program_id=program_id,
            amount=amount,
            decimals=decimals,
        )

        solana_tx_token_balance_dto.additional_properties = d
        return solana_tx_token_balance_dto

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
