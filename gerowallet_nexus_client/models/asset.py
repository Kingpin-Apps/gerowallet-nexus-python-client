from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Asset")


@_attrs_define
class Asset:
    """
    Attributes:
        policy_id (str | Unset):
        unit (str | Unset):
        asset_name (str | Unset):
        fingerprint (str | Unset):
        decimals (int | Unset):
        quantity (str | Unset):
    """

    policy_id: str | Unset = UNSET
    unit: str | Unset = UNSET
    asset_name: str | Unset = UNSET
    fingerprint: str | Unset = UNSET
    decimals: int | Unset = UNSET
    quantity: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_id = self.policy_id

        unit = self.unit

        asset_name = self.asset_name

        fingerprint = self.fingerprint

        decimals = self.decimals

        quantity = self.quantity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_id is not UNSET:
            field_dict["policy_id"] = policy_id
        if unit is not UNSET:
            field_dict["unit"] = unit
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
        policy_id = d.pop("policy_id", UNSET)

        unit = d.pop("unit", UNSET)

        asset_name = d.pop("assetName", UNSET)

        fingerprint = d.pop("fingerprint", UNSET)

        decimals = d.pop("decimals", UNSET)

        quantity = d.pop("quantity", UNSET)

        asset = cls(
            policy_id=policy_id,
            unit=unit,
            asset_name=asset_name,
            fingerprint=fingerprint,
            decimals=decimals,
            quantity=quantity,
        )

        asset.additional_properties = d
        return asset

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
