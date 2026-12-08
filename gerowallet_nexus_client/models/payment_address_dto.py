from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentAddressDto")


@_attrs_define
class PaymentAddressDto:
    """
    Attributes:
        payment_address (None | str | Unset):
        stake_address (None | str | Unset):
    """

    payment_address: None | str | Unset = UNSET
    stake_address: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payment_address: None | str | Unset
        if isinstance(self.payment_address, Unset):
            payment_address = UNSET
        else:
            payment_address = self.payment_address

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if payment_address is not UNSET:
            field_dict["paymentAddress"] = payment_address
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_payment_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_address = _parse_payment_address(d.pop("paymentAddress", UNSET))

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        payment_address_dto = cls(
            payment_address=payment_address,
            stake_address=stake_address,
        )

        payment_address_dto.additional_properties = d
        return payment_address_dto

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
