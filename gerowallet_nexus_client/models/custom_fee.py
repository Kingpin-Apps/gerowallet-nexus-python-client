from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomFee")


@_attrs_define
class CustomFee:
    """
    Attributes:
        max_fee_per_gas (None | str | Unset):
        max_priority_fee_per_gas (None | str | Unset):
        gas_limit (None | str | Unset):
    """

    max_fee_per_gas: None | str | Unset = UNSET
    max_priority_fee_per_gas: None | str | Unset = UNSET
    gas_limit: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_fee_per_gas: None | str | Unset
        if isinstance(self.max_fee_per_gas, Unset):
            max_fee_per_gas = UNSET
        else:
            max_fee_per_gas = self.max_fee_per_gas

        max_priority_fee_per_gas: None | str | Unset
        if isinstance(self.max_priority_fee_per_gas, Unset):
            max_priority_fee_per_gas = UNSET
        else:
            max_priority_fee_per_gas = self.max_priority_fee_per_gas

        gas_limit: None | str | Unset
        if isinstance(self.gas_limit, Unset):
            gas_limit = UNSET
        else:
            gas_limit = self.gas_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_fee_per_gas is not UNSET:
            field_dict["maxFeePerGas"] = max_fee_per_gas
        if max_priority_fee_per_gas is not UNSET:
            field_dict["maxPriorityFeePerGas"] = max_priority_fee_per_gas
        if gas_limit is not UNSET:
            field_dict["gasLimit"] = gas_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_max_fee_per_gas(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_fee_per_gas = _parse_max_fee_per_gas(d.pop("maxFeePerGas", UNSET))

        def _parse_max_priority_fee_per_gas(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_priority_fee_per_gas = _parse_max_priority_fee_per_gas(d.pop("maxPriorityFeePerGas", UNSET))

        def _parse_gas_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gas_limit = _parse_gas_limit(d.pop("gasLimit", UNSET))

        custom_fee = cls(
            max_fee_per_gas=max_fee_per_gas,
            max_priority_fee_per_gas=max_priority_fee_per_gas,
            gas_limit=gas_limit,
        )

        custom_fee.additional_properties = d
        return custom_fee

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
