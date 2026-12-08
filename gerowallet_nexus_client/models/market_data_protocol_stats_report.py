from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_protocol_stats import MarketDataProtocolStats


T = TypeVar("T", bound="MarketDataProtocolStatsReport")


@_attrs_define
class MarketDataProtocolStatsReport:
    """
    Attributes:
        window (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        total (MarketDataProtocolStats | Unset):
        protocols (list[MarketDataProtocolStats] | Unset):
    """

    window: str | Unset = UNSET
    from_: int | Unset = UNSET
    to: int | Unset = UNSET
    total: MarketDataProtocolStats | Unset = UNSET
    protocols: list[MarketDataProtocolStats] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window = self.window

        from_ = self.from_

        to = self.to

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()

        protocols: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.protocols, Unset):
            protocols = []
            for protocols_item_data in self.protocols:
                protocols_item = protocols_item_data.to_dict()
                protocols.append(protocols_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if window is not UNSET:
            field_dict["window"] = window
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if total is not UNSET:
            field_dict["total"] = total
        if protocols is not UNSET:
            field_dict["protocols"] = protocols

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_protocol_stats import MarketDataProtocolStats

        d = dict(src_dict)
        window = d.pop("window", UNSET)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        _total = d.pop("total", UNSET)
        total: MarketDataProtocolStats | Unset
        if isinstance(_total, Unset):
            total = UNSET
        else:
            total = MarketDataProtocolStats.from_dict(_total)

        _protocols = d.pop("protocols", UNSET)
        protocols: list[MarketDataProtocolStats] | Unset = UNSET
        if _protocols is not UNSET:
            protocols = []
            for protocols_item_data in _protocols:
                protocols_item = MarketDataProtocolStats.from_dict(protocols_item_data)

                protocols.append(protocols_item)

        market_data_protocol_stats_report = cls(
            window=window,
            from_=from_,
            to=to,
            total=total,
            protocols=protocols,
        )

        market_data_protocol_stats_report.additional_properties = d
        return market_data_protocol_stats_report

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
