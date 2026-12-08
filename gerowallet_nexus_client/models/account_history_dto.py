from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountHistoryDto")


@_attrs_define
class AccountHistoryDto:
    """A stake account's snapshot for one epoch

    Attributes:
        epoch (int | Unset): Epoch the snapshot was taken for Example: 550.
        active_stake (str | Unset): Active stake in lovelace at that epoch's snapshot Example: 4108712345678.
        pool_id (str | Unset): Pool the account was delegated to for that epoch, bech32 Example:
            pool1pu5jlj4q9w9jlxeu370a3c9myx47md5j5m2str0naunn2q3lkdy.
    """

    epoch: int | Unset = UNSET
    active_stake: str | Unset = UNSET
    pool_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        active_stake = self.active_stake

        pool_id = self.pool_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if active_stake is not UNSET:
            field_dict["activeStake"] = active_stake
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        active_stake = d.pop("activeStake", UNSET)

        pool_id = d.pop("poolId", UNSET)

        account_history_dto = cls(
            epoch=epoch,
            active_stake=active_stake,
            pool_id=pool_id,
        )

        account_history_dto.additional_properties = d
        return account_history_dto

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
