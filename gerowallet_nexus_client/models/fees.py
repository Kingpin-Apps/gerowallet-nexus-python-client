from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.priority import Priority


T = TypeVar("T", bound="Fees")


@_attrs_define
class Fees:
    """
    Attributes:
        base_fee (str | Unset):
        priority (Priority | Unset):
        block_number (int | Unset):
    """

    base_fee: str | Unset = UNSET
    priority: Priority | Unset = UNSET
    block_number: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base_fee = self.base_fee

        priority: dict[str, Any] | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority.to_dict()

        block_number = self.block_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if base_fee is not UNSET:
            field_dict["baseFee"] = base_fee
        if priority is not UNSET:
            field_dict["priority"] = priority
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.priority import Priority

        d = dict(src_dict)
        base_fee = d.pop("baseFee", UNSET)

        _priority = d.pop("priority", UNSET)
        priority: Priority | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = Priority.from_dict(_priority)

        block_number = d.pop("blockNumber", UNSET)

        fees = cls(
            base_fee=base_fee,
            priority=priority,
            block_number=block_number,
        )

        fees.additional_properties = d
        return fees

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
