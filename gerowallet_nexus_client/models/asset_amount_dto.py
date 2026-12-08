from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetAmountDto")


@_attrs_define
class AssetAmountDto:
    """
    Attributes:
        fingerprint (str | Unset):
        quantity (str | Unset):
        policy_id (str | Unset):
        asset_name (str | Unset):
    """

    fingerprint: str | Unset = UNSET
    quantity: str | Unset = UNSET
    policy_id: str | Unset = UNSET
    asset_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fingerprint = self.fingerprint

        quantity = self.quantity

        policy_id = self.policy_id

        asset_name = self.asset_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if policy_id is not UNSET:
            field_dict["policy_id"] = policy_id
        if asset_name is not UNSET:
            field_dict["asset_name"] = asset_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fingerprint = d.pop("fingerprint", UNSET)

        quantity = d.pop("quantity", UNSET)

        policy_id = d.pop("policy_id", UNSET)

        asset_name = d.pop("asset_name", UNSET)

        asset_amount_dto = cls(
            fingerprint=fingerprint,
            quantity=quantity,
            policy_id=policy_id,
            asset_name=asset_name,
        )

        asset_amount_dto.additional_properties = d
        return asset_amount_dto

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
