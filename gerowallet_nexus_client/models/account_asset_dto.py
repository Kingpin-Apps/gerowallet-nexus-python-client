from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountAssetDto")


@_attrs_define
class AccountAssetDto:
    """
    Attributes:
        policy_id (str | Unset):
        asset_name (str | Unset):
        fingerprint (str | Unset):
        decimals (int | Unset):
        quantity (str | Unset):
    """

    policy_id: str | Unset = UNSET
    asset_name: str | Unset = UNSET
    fingerprint: str | Unset = UNSET
    decimals: int | Unset = UNSET
    quantity: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_id = self.policy_id

        asset_name = self.asset_name

        fingerprint = self.fingerprint

        decimals = self.decimals

        quantity = self.quantity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_id is not UNSET:
            field_dict["policyId"] = policy_id
        if asset_name is not UNSET:
            field_dict["assetName"] = asset_name
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_id = d.pop("policyId", UNSET)

        asset_name = d.pop("assetName", UNSET)

        fingerprint = d.pop("fingerprint", UNSET)

        decimals = d.pop("decimals", UNSET)

        quantity = d.pop("quantity", UNSET)

        account_asset_dto = cls(
            policy_id=policy_id,
            asset_name=asset_name,
            fingerprint=fingerprint,
            decimals=decimals,
            quantity=quantity,
        )

        account_asset_dto.additional_properties = d
        return account_asset_dto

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
