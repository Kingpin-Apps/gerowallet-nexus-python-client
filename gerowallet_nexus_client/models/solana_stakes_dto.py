from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.solana_stake_account_dto import SolanaStakeAccountDto


T = TypeVar("T", bound="SolanaStakesDto")


@_attrs_define
class SolanaStakesDto:
    """
    Attributes:
        epoch (int | Unset): The epoch the states were computed for
        accounts (list[SolanaStakeAccountDto] | Unset): Stake accounts whose staker or withdrawer is the address
        truncated (bool | Unset): True when the address controls more than 500 stake accounts: the largest 500 are
            returned
    """

    epoch: int | Unset = UNSET
    accounts: list[SolanaStakeAccountDto] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.accounts, Unset):
            accounts = []
            for accounts_item_data in self.accounts:
                accounts_item = accounts_item_data.to_dict()
                accounts.append(accounts_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.solana_stake_account_dto import SolanaStakeAccountDto

        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        _accounts = d.pop("accounts", UNSET)
        accounts: list[SolanaStakeAccountDto] | Unset = UNSET
        if _accounts is not UNSET:
            accounts = []
            for accounts_item_data in _accounts:
                accounts_item = SolanaStakeAccountDto.from_dict(accounts_item_data)

                accounts.append(accounts_item)

        truncated = d.pop("truncated", UNSET)

        solana_stakes_dto = cls(
            epoch=epoch,
            accounts=accounts,
            truncated=truncated,
        )

        solana_stakes_dto.additional_properties = d
        return solana_stakes_dto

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
