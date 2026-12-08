from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RoutePolicyRule")


@_attrs_define
class RoutePolicyRule:
    """Restricts one token to a fixed set of DEXes. Absent tokens route normally.

    Attributes:
        unit (str): Asset unit: policyId + assetNameHex Example:
            f71b4cf652d8edb33a57928b8b8a546a3c954b7ba24db5583ac79b34534f4e474d41524b4554434150.
        allowed_dexes (list[str]): DEX identifiers this token may be routed through Example: ['SPLASH'].
    """

    unit: str
    allowed_dexes: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit = self.unit

        allowed_dexes = self.allowed_dexes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unit": unit,
                "allowedDexes": allowed_dexes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unit = d.pop("unit")

        allowed_dexes = cast(list[str], d.pop("allowedDexes"))

        route_policy_rule = cls(
            unit=unit,
            allowed_dexes=allowed_dexes,
        )

        route_policy_rule.additional_properties = d
        return route_policy_rule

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
