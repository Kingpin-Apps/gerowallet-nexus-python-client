from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OfferLegDto")


@_attrs_define
class OfferLegDto:
    """
    Attributes:
        token_type (str | Unset):
        amount (str | Unset):
        shielded (bool | Unset):
    """

    token_type: str | Unset = UNSET
    amount: str | Unset = UNSET
    shielded: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_type = self.token_type

        amount = self.amount

        shielded = self.shielded

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if token_type is not UNSET:
            field_dict["tokenType"] = token_type
        if amount is not UNSET:
            field_dict["amount"] = amount
        if shielded is not UNSET:
            field_dict["shielded"] = shielded

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token_type = d.pop("tokenType", UNSET)

        amount = d.pop("amount", UNSET)

        shielded = d.pop("shielded", UNSET)

        offer_leg_dto = cls(
            token_type=token_type,
            amount=amount,
            shielded=shielded,
        )

        offer_leg_dto.additional_properties = d
        return offer_leg_dto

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
