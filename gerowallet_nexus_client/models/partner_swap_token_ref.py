from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerSwapTokenRef")


@_attrs_define
class PartnerSwapTokenRef:
    """One side of a swap: the token unit, plus its ticker and name when the token registry knows them.

    Attributes:
        unit (str | Unset): Token unit: 'lovelace' for ADA, otherwise policyId + assetNameHex. Example:
            279c909f348e533da5808898f87f9a14bb2c3dfbbacccd631d927a3f534e454b.
        ticker (str | Unset): Registry ticker, or null when the registry does not know the unit. Example: SNEK.
        name (str | Unset): Registry name, or null when the registry does not know the unit. Example: Snek.
    """

    unit: str | Unset = UNSET
    ticker: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit = self.unit

        ticker = self.ticker

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unit is not UNSET:
            field_dict["unit"] = unit
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unit = d.pop("unit", UNSET)

        ticker = d.pop("ticker", UNSET)

        name = d.pop("name", UNSET)

        partner_swap_token_ref = cls(
            unit=unit,
            ticker=ticker,
            name=name,
        )

        partner_swap_token_ref.additional_properties = d
        return partner_swap_token_ref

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
