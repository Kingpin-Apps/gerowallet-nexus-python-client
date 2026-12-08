from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataSwapTrader")


@_attrs_define
class MarketDataSwapTrader:
    """
    Attributes:
        stake_address (str | Unset):
        payment_credential (str | Unset):
        payment_credential_type (str | Unset):
        address (str | Unset):
        source (str | Unset):
        confidence (str | Unset):
        flags (list[str] | Unset):
    """

    stake_address: str | Unset = UNSET
    payment_credential: str | Unset = UNSET
    payment_credential_type: str | Unset = UNSET
    address: str | Unset = UNSET
    source: str | Unset = UNSET
    confidence: str | Unset = UNSET
    flags: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        payment_credential = self.payment_credential

        payment_credential_type = self.payment_credential_type

        address = self.address

        source = self.source

        confidence = self.confidence

        flags: list[str] | Unset = UNSET
        if not isinstance(self.flags, Unset):
            flags = self.flags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if payment_credential is not UNSET:
            field_dict["paymentCredential"] = payment_credential
        if payment_credential_type is not UNSET:
            field_dict["paymentCredentialType"] = payment_credential_type
        if address is not UNSET:
            field_dict["address"] = address
        if source is not UNSET:
            field_dict["source"] = source
        if confidence is not UNSET:
            field_dict["confidence"] = confidence
        if flags is not UNSET:
            field_dict["flags"] = flags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stake_address = d.pop("stakeAddress", UNSET)

        payment_credential = d.pop("paymentCredential", UNSET)

        payment_credential_type = d.pop("paymentCredentialType", UNSET)

        address = d.pop("address", UNSET)

        source = d.pop("source", UNSET)

        confidence = d.pop("confidence", UNSET)

        flags = cast(list[str], d.pop("flags", UNSET))

        market_data_swap_trader = cls(
            stake_address=stake_address,
            payment_credential=payment_credential,
            payment_credential_type=payment_credential_type,
            address=address,
            source=source,
            confidence=confidence,
            flags=flags,
        )

        market_data_swap_trader.additional_properties = d
        return market_data_swap_trader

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
