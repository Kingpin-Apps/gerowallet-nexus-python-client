from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataIndexedUtxos")


@_attrs_define
class MarketDataIndexedUtxos:
    """The wallet's indexed UTxOs: exact up to the limit, a lower bound above it.

    Attributes:
        exact (int | Unset): Exact count, for a STANDARD wallet.
        at_least (int | Unset): Lower bound, for a LARGE wallet.
    """

    exact: int | Unset = UNSET
    at_least: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exact = self.exact

        at_least = self.at_least

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if exact is not UNSET:
            field_dict["exact"] = exact
        if at_least is not UNSET:
            field_dict["atLeast"] = at_least

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exact = d.pop("exact", UNSET)

        at_least = d.pop("atLeast", UNSET)

        market_data_indexed_utxos = cls(
            exact=exact,
            at_least=at_least,
        )

        market_data_indexed_utxos.additional_properties = d
        return market_data_indexed_utxos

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
