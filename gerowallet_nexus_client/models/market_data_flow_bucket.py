from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataFlowBucket")


@_attrs_define
class MarketDataFlowBucket:
    """
    Attributes:
        bucket (str | Unset):
        buy_volume_ada (float | Unset):
        sell_volume_ada (float | Unset):
        net_flow_ada (float | Unset):
        trades (int | Unset):
    """

    bucket: str | Unset = UNSET
    buy_volume_ada: float | Unset = UNSET
    sell_volume_ada: float | Unset = UNSET
    net_flow_ada: float | Unset = UNSET
    trades: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        buy_volume_ada = self.buy_volume_ada

        sell_volume_ada = self.sell_volume_ada

        net_flow_ada = self.net_flow_ada

        trades = self.trades

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if buy_volume_ada is not UNSET:
            field_dict["buyVolumeAda"] = buy_volume_ada
        if sell_volume_ada is not UNSET:
            field_dict["sellVolumeAda"] = sell_volume_ada
        if net_flow_ada is not UNSET:
            field_dict["netFlowAda"] = net_flow_ada
        if trades is not UNSET:
            field_dict["trades"] = trades

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bucket = d.pop("bucket", UNSET)

        buy_volume_ada = d.pop("buyVolumeAda", UNSET)

        sell_volume_ada = d.pop("sellVolumeAda", UNSET)

        net_flow_ada = d.pop("netFlowAda", UNSET)

        trades = d.pop("trades", UNSET)

        market_data_flow_bucket = cls(
            bucket=bucket,
            buy_volume_ada=buy_volume_ada,
            sell_volume_ada=sell_volume_ada,
            net_flow_ada=net_flow_ada,
            trades=trades,
        )

        market_data_flow_bucket.additional_properties = d
        return market_data_flow_bucket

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
