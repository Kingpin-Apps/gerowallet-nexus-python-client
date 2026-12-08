from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Fee")


@_attrs_define
class Fee:
    """The partner fee configured on the key.

    Attributes:
        enabled (bool | None | Unset): Master switch. When false no partner fee is taken at all.
        bps (int | None | Unset): Margin in basis points (1 bps = 0.01%). Example: 300.
        fixed_lovelace (int | None | Unset): Fixed fee in lovelace, null for none. Example: 1200000.
        max_lovelace (int | None | Unset): Cap on the total fee in lovelace, null for none.
        payout_address_set (bool | None | Unset): Whether a payout address is stored on the key.
        payout_address_valid (bool | None | Unset): Whether the stored payout address is a valid Cardano address on the
            key's own network (mainnet address on a mainnet key, testnet address on a preprod key). False means accruals
            cannot be paid out.
        payout_frequency (None | str | Unset): Payout cadence: daily or monthly. Example: monthly.
        payout_address (None | str | Unset): The payout address. Returned only to the key's owner over a browser
            session, never to a caller presenting the key.
    """

    enabled: bool | None | Unset = UNSET
    bps: int | None | Unset = UNSET
    fixed_lovelace: int | None | Unset = UNSET
    max_lovelace: int | None | Unset = UNSET
    payout_address_set: bool | None | Unset = UNSET
    payout_address_valid: bool | None | Unset = UNSET
    payout_frequency: None | str | Unset = UNSET
    payout_address: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        bps: int | None | Unset
        if isinstance(self.bps, Unset):
            bps = UNSET
        else:
            bps = self.bps

        fixed_lovelace: int | None | Unset
        if isinstance(self.fixed_lovelace, Unset):
            fixed_lovelace = UNSET
        else:
            fixed_lovelace = self.fixed_lovelace

        max_lovelace: int | None | Unset
        if isinstance(self.max_lovelace, Unset):
            max_lovelace = UNSET
        else:
            max_lovelace = self.max_lovelace

        payout_address_set: bool | None | Unset
        if isinstance(self.payout_address_set, Unset):
            payout_address_set = UNSET
        else:
            payout_address_set = self.payout_address_set

        payout_address_valid: bool | None | Unset
        if isinstance(self.payout_address_valid, Unset):
            payout_address_valid = UNSET
        else:
            payout_address_valid = self.payout_address_valid

        payout_frequency: None | str | Unset
        if isinstance(self.payout_frequency, Unset):
            payout_frequency = UNSET
        else:
            payout_frequency = self.payout_frequency

        payout_address: None | str | Unset
        if isinstance(self.payout_address, Unset):
            payout_address = UNSET
        else:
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

        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("enabled", UNSET))

        def _parse_bps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bps = _parse_bps(d.pop("bps", UNSET))

        def _parse_fixed_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fixed_lovelace = _parse_fixed_lovelace(d.pop("fixedLovelace", UNSET))

        def _parse_max_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_lovelace = _parse_max_lovelace(d.pop("maxLovelace", UNSET))

        def _parse_payout_address_set(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        payout_address_set = _parse_payout_address_set(d.pop("payoutAddressSet", UNSET))

        def _parse_payout_address_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        payout_address_valid = _parse_payout_address_valid(d.pop("payoutAddressValid", UNSET))

        def _parse_payout_frequency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payout_frequency = _parse_payout_frequency(d.pop("payoutFrequency", UNSET))

        def _parse_payout_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payout_address = _parse_payout_address(d.pop("payoutAddress", UNSET))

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
