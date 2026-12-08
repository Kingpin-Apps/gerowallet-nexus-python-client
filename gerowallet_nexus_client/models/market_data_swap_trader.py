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
        stake_address (None | str | Unset):
        payment_credential (None | str | Unset):
        payment_credential_type (None | str | Unset):
        address (None | str | Unset):
        source (None | str | Unset):
        confidence (None | str | Unset):
        flags (list[str] | None | Unset):
    """

    stake_address: None | str | Unset = UNSET
    payment_credential: None | str | Unset = UNSET
    payment_credential_type: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    source: None | str | Unset = UNSET
    confidence: None | str | Unset = UNSET
    flags: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        payment_credential: None | str | Unset
        if isinstance(self.payment_credential, Unset):
            payment_credential = UNSET
        else:
            payment_credential = self.payment_credential

        payment_credential_type: None | str | Unset
        if isinstance(self.payment_credential_type, Unset):
            payment_credential_type = UNSET
        else:
            payment_credential_type = self.payment_credential_type

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        confidence: None | str | Unset
        if isinstance(self.confidence, Unset):
            confidence = UNSET
        else:
            confidence = self.confidence

        flags: list[str] | None | Unset
        if isinstance(self.flags, Unset):
            flags = UNSET
        elif isinstance(self.flags, list):
            flags = self.flags

        else:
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

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_payment_credential(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_credential = _parse_payment_credential(d.pop("paymentCredential", UNSET))

        def _parse_payment_credential_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_credential_type = _parse_payment_credential_type(d.pop("paymentCredentialType", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        def _parse_confidence(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        confidence = _parse_confidence(d.pop("confidence", UNSET))

        def _parse_flags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                flags_type_0 = cast(list[str], data)

                return flags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        flags = _parse_flags(d.pop("flags", UNSET))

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
