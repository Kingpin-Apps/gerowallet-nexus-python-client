from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataFlowBucket")


@_attrs_define
class MarketDataFlowBucket:
    """
    Attributes:
        bucket (None | str | Unset):
        buy_volume_ada (float | None | Unset):
        sell_volume_ada (float | None | Unset):
        net_flow_ada (float | None | Unset):
        trades (int | None | Unset):
    """

    bucket: None | str | Unset = UNSET
    buy_volume_ada: float | None | Unset = UNSET
    sell_volume_ada: float | None | Unset = UNSET
    net_flow_ada: float | None | Unset = UNSET
    trades: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket: None | str | Unset
        if isinstance(self.bucket, Unset):
            bucket = UNSET
        else:
            bucket = self.bucket

        buy_volume_ada: float | None | Unset
        if isinstance(self.buy_volume_ada, Unset):
            buy_volume_ada = UNSET
        else:
            buy_volume_ada = self.buy_volume_ada

        sell_volume_ada: float | None | Unset
        if isinstance(self.sell_volume_ada, Unset):
            sell_volume_ada = UNSET
        else:
            sell_volume_ada = self.sell_volume_ada

        net_flow_ada: float | None | Unset
        if isinstance(self.net_flow_ada, Unset):
            net_flow_ada = UNSET
        else:
            net_flow_ada = self.net_flow_ada

        trades: int | None | Unset
        if isinstance(self.trades, Unset):
            trades = UNSET
        else:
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

        def _parse_bucket(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bucket = _parse_bucket(d.pop("bucket", UNSET))

        def _parse_buy_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        buy_volume_ada = _parse_buy_volume_ada(d.pop("buyVolumeAda", UNSET))

        def _parse_sell_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sell_volume_ada = _parse_sell_volume_ada(d.pop("sellVolumeAda", UNSET))

        def _parse_net_flow_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        net_flow_ada = _parse_net_flow_ada(d.pop("netFlowAda", UNSET))

        def _parse_trades(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trades = _parse_trades(d.pop("trades", UNSET))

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
