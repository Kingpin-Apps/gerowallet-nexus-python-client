from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MaxAdaResponse")


@_attrs_define
class MaxAdaResponse:
    """
    Attributes:
        max_lovelace (None | str | Unset):
        estimated_fee (None | str | Unset):
        change_min_utxo (None | str | Unset):
        total_balance (None | str | Unset):
    """

    max_lovelace: None | str | Unset = UNSET
    estimated_fee: None | str | Unset = UNSET
    change_min_utxo: None | str | Unset = UNSET
    total_balance: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_lovelace: None | str | Unset
        if isinstance(self.max_lovelace, Unset):
            max_lovelace = UNSET
        else:
            max_lovelace = self.max_lovelace

        estimated_fee: None | str | Unset
        if isinstance(self.estimated_fee, Unset):
            estimated_fee = UNSET
        else:
            estimated_fee = self.estimated_fee

        change_min_utxo: None | str | Unset
        if isinstance(self.change_min_utxo, Unset):
            change_min_utxo = UNSET
        else:
            change_min_utxo = self.change_min_utxo

        total_balance: None | str | Unset
        if isinstance(self.total_balance, Unset):
            total_balance = UNSET
        else:
            total_balance = self.total_balance

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_lovelace is not UNSET:
            field_dict["max_lovelace"] = max_lovelace
        if estimated_fee is not UNSET:
            field_dict["estimated_fee"] = estimated_fee
        if change_min_utxo is not UNSET:
            field_dict["change_min_utxo"] = change_min_utxo
        if total_balance is not UNSET:
            field_dict["total_balance"] = total_balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_max_lovelace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_lovelace = _parse_max_lovelace(d.pop("max_lovelace", UNSET))

        def _parse_estimated_fee(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimated_fee = _parse_estimated_fee(d.pop("estimated_fee", UNSET))

        def _parse_change_min_utxo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change_min_utxo = _parse_change_min_utxo(d.pop("change_min_utxo", UNSET))

        def _parse_total_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_balance = _parse_total_balance(d.pop("total_balance", UNSET))

        max_ada_response = cls(
            max_lovelace=max_lovelace,
            estimated_fee=estimated_fee,
            change_min_utxo=change_min_utxo,
            total_balance=total_balance,
        )

        max_ada_response.additional_properties = d
        return max_ada_response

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
