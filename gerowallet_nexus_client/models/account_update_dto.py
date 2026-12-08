from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_update_dto_action import AccountUpdateDtoAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountUpdateDto")


@_attrs_define
class AccountUpdateDto:
    """A stake registration or deregistration certificate

    Attributes:
        action (AccountUpdateDtoAction | Unset): What the certificate did to the account Example: REGISTRATION.
        tx_hash (str | Unset): Transaction carrying the certificate Example:
            841cca81da918feb9fa7257a34630eac95794be712ed3faae6df64f215ce25f2.
        slot (int | Unset): Absolute slot of that transaction Example: 4493600.
        epoch (int | Unset): Epoch of that transaction Example: 208.
        cert_index (int | Unset): Index of the certificate within its transaction Example: 0.
    """

    action: AccountUpdateDtoAction | Unset = UNSET
    tx_hash: str | Unset = UNSET
    slot: int | Unset = UNSET
    epoch: int | Unset = UNSET
    cert_index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value

        tx_hash = self.tx_hash

        slot = self.slot

        epoch = self.epoch

        cert_index = self.cert_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if slot is not UNSET:
            field_dict["slot"] = slot
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if cert_index is not UNSET:
            field_dict["certIndex"] = cert_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: AccountUpdateDtoAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = AccountUpdateDtoAction(_action)

        tx_hash = d.pop("txHash", UNSET)

        slot = d.pop("slot", UNSET)

        epoch = d.pop("epoch", UNSET)

        cert_index = d.pop("certIndex", UNSET)

        account_update_dto = cls(
            action=action,
            tx_hash=tx_hash,
            slot=slot,
            epoch=epoch,
            cert_index=cert_index,
        )

        account_update_dto.additional_properties = d
        return account_update_dto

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
