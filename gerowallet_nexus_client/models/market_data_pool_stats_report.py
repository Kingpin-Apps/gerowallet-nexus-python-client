from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_pool_stats import MarketDataPoolStats


T = TypeVar("T", bound="MarketDataPoolStatsReport")


@_attrs_define
class MarketDataPoolStatsReport:
    """
    Attributes:
        window (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        pools (list[MarketDataPoolStats] | Unset):
    """

    window: str | Unset = UNSET
    from_: int | Unset = UNSET
    to: int | Unset = UNSET
    pools: list[MarketDataPoolStats] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window = self.window

        from_ = self.from_

        to = self.to

        pools: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pools, Unset):
            pools = []
            for pools_item_data in self.pools:
                pools_item = pools_item_data.to_dict()
                pools.append(pools_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if window is not UNSET:
            field_dict["window"] = window
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if pools is not UNSET:
            field_dict["pools"] = pools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_pool_stats import MarketDataPoolStats

        d = dict(src_dict)
        window = d.pop("window", UNSET)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        _pools = d.pop("pools", UNSET)
        pools: list[MarketDataPoolStats] | Unset = UNSET
        if _pools is not UNSET:
            pools = []
            for pools_item_data in _pools:
                pools_item = MarketDataPoolStats.from_dict(pools_item_data)

                pools.append(pools_item)

        market_data_pool_stats_report = cls(
            window=window,
            from_=from_,
            to=to,
            pools=pools,
        )

        market_data_pool_stats_report.additional_properties = d
        return market_data_pool_stats_report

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
