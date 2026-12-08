from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MintAsset")


@_attrs_define
class MintAsset:
    """
    Attributes:
        policy_id (str | Unset):
        asset_name_hex (str | Unset):
        quantity (int | Unset):
    """

    policy_id: str | Unset = UNSET
    asset_name_hex: str | Unset = UNSET
    quantity: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_id = self.policy_id

        asset_name_hex = self.asset_name_hex

        quantity = self.quantity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_id is not UNSET:
            field_dict["policy_id"] = policy_id
        if asset_name_hex is not UNSET:
            field_dict["asset_name_hex"] = asset_name_hex
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_id = d.pop("policy_id", UNSET)

        asset_name_hex = d.pop("asset_name_hex", UNSET)

        quantity = d.pop("quantity", UNSET)

        mint_asset = cls(
            policy_id=policy_id,
            asset_name_hex=asset_name_hex,
            quantity=quantity,
        )

        mint_asset.additional_properties = d
        return mint_asset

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
