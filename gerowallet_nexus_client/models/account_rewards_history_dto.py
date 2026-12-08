from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountRewardsHistoryDto")


@_attrs_define
class AccountRewardsHistoryDto:
    """
    Attributes:
        epoch (int | Unset):
        amount (str | Unset):
        pool_id (str | Unset):
        type_ (str | Unset):
        spendable_epoch (int | Unset):
        stake_address (str | Unset):
    """

    epoch: int | Unset = UNSET
    amount: str | Unset = UNSET
    pool_id: str | Unset = UNSET
    type_: str | Unset = UNSET
    spendable_epoch: int | Unset = UNSET
    stake_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        amount = self.amount

        pool_id = self.pool_id

        type_ = self.type_

        spendable_epoch = self.spendable_epoch

        stake_address = self.stake_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if amount is not UNSET:
            field_dict["amount"] = amount
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if spendable_epoch is not UNSET:
            field_dict["spendableEpoch"] = spendable_epoch
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        amount = d.pop("amount", UNSET)

        pool_id = d.pop("poolId", UNSET)

        type_ = d.pop("type", UNSET)

        spendable_epoch = d.pop("spendableEpoch", UNSET)

        stake_address = d.pop("stakeAddress", UNSET)

        account_rewards_history_dto = cls(
            epoch=epoch,
            amount=amount,
            pool_id=pool_id,
            type_=type_,
            spendable_epoch=spendable_epoch,
            stake_address=stake_address,
        )

        account_rewards_history_dto.additional_properties = d
        return account_rewards_history_dto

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
