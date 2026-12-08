from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaAccountDto")


@_attrs_define
class SolanaAccountDto:
    """A Solana account: owner program, balance and, when the node can decode it, its parsed data

    Attributes:
        address (None | str | Unset): Base58 address Example: 9WzDXwBbmkg8ZTbNMqUxvQRAyrZzDsGYdLVL9zYtAWWM.
        exists (bool | None | Unset): False when the account does not exist (all other fields are then null)
        lamports (int | None | Unset): Balance in lamports Example: 2039280.
        owner (None | str | Unset): Owner program (base58) Example: TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA.
        executable (bool | None | Unset): Whether the account is an executable program
        space (int | None | Unset): Data length in bytes
        program (None | str | Unset): Parsing program name as the node reports it, e.g. spl-token, address-lookup-table
        parsed (Any | None | Unset): Decoded data as the node reports it ({type, info}); null when it cannot decode the
            account
    """

    address: None | str | Unset = UNSET
    exists: bool | None | Unset = UNSET
    lamports: int | None | Unset = UNSET
    owner: None | str | Unset = UNSET
    executable: bool | None | Unset = UNSET
    space: int | None | Unset = UNSET
    program: None | str | Unset = UNSET
    parsed: Any | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        exists: bool | None | Unset
        if isinstance(self.exists, Unset):
            exists = UNSET
        else:
            exists = self.exists

        lamports: int | None | Unset
        if isinstance(self.lamports, Unset):
            lamports = UNSET
        else:
            lamports = self.lamports

        owner: None | str | Unset
        if isinstance(self.owner, Unset):
            owner = UNSET
        else:
            owner = self.owner

        executable: bool | None | Unset
        if isinstance(self.executable, Unset):
            executable = UNSET
        else:
            executable = self.executable

        space: int | None | Unset
        if isinstance(self.space, Unset):
            space = UNSET
        else:
            space = self.space

        program: None | str | Unset
        if isinstance(self.program, Unset):
            program = UNSET
        else:
            program = self.program

        parsed: Any | None | Unset
        if isinstance(self.parsed, Unset):
            parsed = UNSET
        else:
            parsed = self.parsed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if exists is not UNSET:
            field_dict["exists"] = exists
        if lamports is not UNSET:
            field_dict["lamports"] = lamports
        if owner is not UNSET:
            field_dict["owner"] = owner
        if executable is not UNSET:
            field_dict["executable"] = executable
        if space is not UNSET:
            field_dict["space"] = space
        if program is not UNSET:
            field_dict["program"] = program
        if parsed is not UNSET:
            field_dict["parsed"] = parsed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_exists(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exists = _parse_exists(d.pop("exists", UNSET))

        def _parse_lamports(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lamports = _parse_lamports(d.pop("lamports", UNSET))

        def _parse_owner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner = _parse_owner(d.pop("owner", UNSET))

        def _parse_executable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        executable = _parse_executable(d.pop("executable", UNSET))

        def _parse_space(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        space = _parse_space(d.pop("space", UNSET))

        def _parse_program(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        program = _parse_program(d.pop("program", UNSET))

        def _parse_parsed(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        parsed = _parse_parsed(d.pop("parsed", UNSET))

        solana_account_dto = cls(
            address=address,
            exists=exists,
            lamports=lamports,
            owner=owner,
            executable=executable,
            space=space,
            program=program,
            parsed=parsed,
        )

        solana_account_dto.additional_properties = d
        return solana_account_dto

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
