from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaTokenBalanceDto")


@_attrs_define
class SolanaTokenBalanceDto:
    """SPL Token or Token-2022 balance held by an owner

    Attributes:
        mint (str | Unset): Token mint address Example: EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v.
        owner (str | Unset): Wallet that owns the token account
        token_account (None | str | Unset): Token account address; null when served from the indexer
        amount (str | Unset): Raw amount in base units, as a decimal string (u64) Example: 2500000.
        decimals (int | Unset): Mint decimals Example: 6.
        program_id (None | str | Unset): Token program: Tokenkeg... (SPL Token) or TokenzQd... (Token-2022); null when
            served from the indexer
    """

    mint: str | Unset = UNSET
    owner: str | Unset = UNSET
    token_account: None | str | Unset = UNSET
    amount: str | Unset = UNSET
    decimals: int | Unset = UNSET
    program_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mint = self.mint

        owner = self.owner

        token_account: None | str | Unset
        if isinstance(self.token_account, Unset):
            token_account = UNSET
        else:
            token_account = self.token_account

        amount = self.amount

        decimals = self.decimals

        program_id: None | str | Unset
        if isinstance(self.program_id, Unset):
            program_id = UNSET
        else:
            program_id = self.program_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mint is not UNSET:
            field_dict["mint"] = mint
        if owner is not UNSET:
            field_dict["owner"] = owner
        if token_account is not UNSET:
            field_dict["tokenAccount"] = token_account
        if amount is not UNSET:
            field_dict["amount"] = amount
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if program_id is not UNSET:
            field_dict["programId"] = program_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mint = d.pop("mint", UNSET)

        owner = d.pop("owner", UNSET)

        def _parse_token_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_account = _parse_token_account(d.pop("tokenAccount", UNSET))

        amount = d.pop("amount", UNSET)

        decimals = d.pop("decimals", UNSET)

        def _parse_program_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        program_id = _parse_program_id(d.pop("programId", UNSET))

        solana_token_balance_dto = cls(
            mint=mint,
            owner=owner,
            token_account=token_account,
            amount=amount,
            decimals=decimals,
            program_id=program_id,
        )

        solana_token_balance_dto.additional_properties = d
        return solana_token_balance_dto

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
