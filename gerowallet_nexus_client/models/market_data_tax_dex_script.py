from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTaxDexScript")


@_attrs_define
class MarketDataTaxDexScript:
    """
    Attributes:
        dex (str | Unset):
        role (str | Unset):
        payment_credential (str | Unset):
    """

    dex: str | Unset = UNSET
    role: str | Unset = UNSET
    payment_credential: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dex = self.dex

        role = self.role

        payment_credential = self.payment_credential

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dex is not UNSET:
            field_dict["dex"] = dex
        if role is not UNSET:
            field_dict["role"] = role
        if payment_credential is not UNSET:
            field_dict["paymentCredential"] = payment_credential

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dex = d.pop("dex", UNSET)

        role = d.pop("role", UNSET)

        payment_credential = d.pop("paymentCredential", UNSET)

        market_data_tax_dex_script = cls(
            dex=dex,
            role=role,
            payment_credential=payment_credential,
        )

        market_data_tax_dex_script.additional_properties = d
        return market_data_tax_dex_script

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
