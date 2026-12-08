from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_fee import CustomFee


T = TypeVar("T", bound="FeeChoice")


@_attrs_define
class FeeChoice:
    """
    Attributes:
        tier (str | Unset):
        custom (CustomFee | Unset):
    """

    tier: str | Unset = UNSET
    custom: CustomFee | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tier = self.tier

        custom: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom, Unset):
            custom = self.custom.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tier is not UNSET:
            field_dict["tier"] = tier
        if custom is not UNSET:
            field_dict["custom"] = custom

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_fee import CustomFee

        d = dict(src_dict)
        tier = d.pop("tier", UNSET)

        _custom = d.pop("custom", UNSET)
        custom: CustomFee | Unset
        if isinstance(_custom, Unset):
            custom = UNSET
        else:
            custom = CustomFee.from_dict(_custom)

        fee_choice = cls(
            tier=tier,
            custom=custom,
        )

        fee_choice.additional_properties = d
        return fee_choice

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
