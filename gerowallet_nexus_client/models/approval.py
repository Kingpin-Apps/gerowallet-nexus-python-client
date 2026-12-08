from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Approval")


@_attrs_define
class Approval:
    """
    Attributes:
        log_index (int | Unset):
        contract (str | Unset):
        owner (str | Unset):
        spender (str | Unset):
        amount (str | Unset):
    """

    log_index: int | Unset = UNSET
    contract: str | Unset = UNSET
    owner: str | Unset = UNSET
    spender: str | Unset = UNSET
    amount: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        log_index = self.log_index

        contract = self.contract

        owner = self.owner

        spender = self.spender

        amount = self.amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if log_index is not UNSET:
            field_dict["logIndex"] = log_index
        if contract is not UNSET:
            field_dict["contract"] = contract
        if owner is not UNSET:
            field_dict["owner"] = owner
        if spender is not UNSET:
            field_dict["spender"] = spender
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        log_index = d.pop("logIndex", UNSET)

        contract = d.pop("contract", UNSET)

        owner = d.pop("owner", UNSET)

        spender = d.pop("spender", UNSET)

        amount = d.pop("amount", UNSET)

        approval = cls(
            log_index=log_index,
            contract=contract,
            owner=owner,
            spender=spender,
            amount=amount,
        )

        approval.additional_properties = d
        return approval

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
