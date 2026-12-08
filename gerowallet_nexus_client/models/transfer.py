from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Transfer")


@_attrs_define
class Transfer:
    """
    Attributes:
        from_wallet (None | str | Unset):
        to_wallet (None | str | Unset):
    """

    from_wallet: None | str | Unset = UNSET
    to_wallet: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_wallet: None | str | Unset
        if isinstance(self.from_wallet, Unset):
            from_wallet = UNSET
        else:
            from_wallet = self.from_wallet

        to_wallet: None | str | Unset
        if isinstance(self.to_wallet, Unset):
            to_wallet = UNSET
        else:
            to_wallet = self.to_wallet

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_wallet is not UNSET:
            field_dict["fromWallet"] = from_wallet
        if to_wallet is not UNSET:
            field_dict["toWallet"] = to_wallet

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_from_wallet(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_wallet = _parse_from_wallet(d.pop("fromWallet", UNSET))

        def _parse_to_wallet(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to_wallet = _parse_to_wallet(d.pop("toWallet", UNSET))

        transfer = cls(
            from_wallet=from_wallet,
            to_wallet=to_wallet,
        )

        transfer.additional_properties = d
        return transfer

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
