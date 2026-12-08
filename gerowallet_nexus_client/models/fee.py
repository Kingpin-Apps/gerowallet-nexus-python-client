from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Fee")


@_attrs_define
class Fee:
    """The partner fee configured on the key.

    Attributes:
        enabled (bool | Unset): Master switch. When false no partner fee is taken at all.
        bps (int | Unset): Margin in basis points (1 bps = 0.01%). Example: 300.
        fixed_lovelace (int | Unset): Fixed fee in lovelace, null for none. Example: 1200000.
        max_lovelace (int | Unset): Cap on the total fee in lovelace, null for none.
        payout_address_set (bool | Unset): Whether a payout address is stored on the key.
        payout_address_valid (bool | Unset): Whether the stored payout address is a valid Cardano address on the key's
            own network (mainnet address on a mainnet key, testnet address on a preprod key). False means accruals cannot be
            paid out.
        payout_frequency (str | Unset): Payout cadence: daily or monthly. Example: monthly.
        payout_address (str | Unset): The payout address. Returned only to the key's owner over a browser session, never
            to a caller presenting the key.
    """

    enabled: bool | Unset = UNSET
    bps: int | Unset = UNSET
    fixed_lovelace: int | Unset = UNSET
    max_lovelace: int | Unset = UNSET
    payout_address_set: bool | Unset = UNSET
    payout_address_valid: bool | Unset = UNSET
    payout_frequency: str | Unset = UNSET
    payout_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        bps = self.bps

        fixed_lovelace = self.fixed_lovelace

        max_lovelace = self.max_lovelace

        payout_address_set = self.payout_address_set

        payout_address_valid = self.payout_address_valid

        payout_frequency = self.payout_frequency

        payout_address = self.payout_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if bps is not UNSET:
            field_dict["bps"] = bps
        if fixed_lovelace is not UNSET:
            field_dict["fixedLovelace"] = fixed_lovelace
        if max_lovelace is not UNSET:
            field_dict["maxLovelace"] = max_lovelace
        if payout_address_set is not UNSET:
            field_dict["payoutAddressSet"] = payout_address_set
        if payout_address_valid is not UNSET:
            field_dict["payoutAddressValid"] = payout_address_valid
        if payout_frequency is not UNSET:
            field_dict["payoutFrequency"] = payout_frequency
        if payout_address is not UNSET:
            field_dict["payoutAddress"] = payout_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        bps = d.pop("bps", UNSET)

        fixed_lovelace = d.pop("fixedLovelace", UNSET)

        max_lovelace = d.pop("maxLovelace", UNSET)

        payout_address_set = d.pop("payoutAddressSet", UNSET)

        payout_address_valid = d.pop("payoutAddressValid", UNSET)

        payout_frequency = d.pop("payoutFrequency", UNSET)

        payout_address = d.pop("payoutAddress", UNSET)

        fee = cls(
            enabled=enabled,
            bps=bps,
            fixed_lovelace=fixed_lovelace,
            max_lovelace=max_lovelace,
            payout_address_set=payout_address_set,
            payout_address_valid=payout_address_valid,
            payout_frequency=payout_frequency,
            payout_address=payout_address,
        )

        fee.additional_properties = d
        return fee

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
