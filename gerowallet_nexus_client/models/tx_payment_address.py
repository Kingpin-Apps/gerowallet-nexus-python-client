from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TxPaymentAddress")


@_attrs_define
class TxPaymentAddress:
    """
    Attributes:
        bech32 (None | str | Unset):
        cred (None | str | Unset):
    """

    bech32: None | str | Unset = UNSET
    cred: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bech32: None | str | Unset
        if isinstance(self.bech32, Unset):
            bech32 = UNSET
        else:
            bech32 = self.bech32

        cred: None | str | Unset
        if isinstance(self.cred, Unset):
            cred = UNSET
        else:
            cred = self.cred

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bech32 is not UNSET:
            field_dict["bech32"] = bech32
        if cred is not UNSET:
            field_dict["cred"] = cred

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_bech32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bech32 = _parse_bech32(d.pop("bech32", UNSET))

        def _parse_cred(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cred = _parse_cred(d.pop("cred", UNSET))

        tx_payment_address = cls(
            bech32=bech32,
            cred=cred,
        )

        tx_payment_address.additional_properties = d
        return tx_payment_address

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
