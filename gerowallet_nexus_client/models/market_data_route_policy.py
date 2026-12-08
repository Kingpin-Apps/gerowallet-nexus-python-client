from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataRoutePolicy")


@_attrs_define
class MarketDataRoutePolicy:
    """
    Attributes:
        unrestricted (bool | None | Unset):
    """

    unrestricted: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unrestricted: bool | None | Unset
        if isinstance(self.unrestricted, Unset):
            unrestricted = UNSET
        else:
            unrestricted = self.unrestricted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unrestricted is not UNSET:
            field_dict["unrestricted"] = unrestricted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_unrestricted(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        unrestricted = _parse_unrestricted(d.pop("unrestricted", UNSET))

        market_data_route_policy = cls(
            unrestricted=unrestricted,
        )

        market_data_route_policy.additional_properties = d
        return market_data_route_policy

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
