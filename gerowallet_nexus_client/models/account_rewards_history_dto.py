from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountRewardsHistoryDto")


@_attrs_define
class AccountRewardsHistoryDto:
    """
    Attributes:
        epoch (int | None | Unset):
        amount (None | str | Unset):
        pool_id (None | str | Unset):
        type_ (None | str | Unset):
        spendable_epoch (int | None | Unset):
        stake_address (None | str | Unset):
    """

    epoch: int | None | Unset = UNSET
    amount: None | str | Unset = UNSET
    pool_id: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    spendable_epoch: int | None | Unset = UNSET
    stake_address: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        spendable_epoch: int | None | Unset
        if isinstance(self.spendable_epoch, Unset):
            spendable_epoch = UNSET
        else:
            spendable_epoch = self.spendable_epoch

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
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

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_spendable_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spendable_epoch = _parse_spendable_epoch(d.pop("spendableEpoch", UNSET))

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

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
