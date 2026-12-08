from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_reference_status import MarketDataReferenceStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataReference")


@_attrs_define
class MarketDataReference:
    """
    Attributes:
        price_ada (float | None | Unset):
        candle_start_epoch_sec (int | None | Unset):
        candle_end_epoch_sec (int | None | Unset):
        status (MarketDataReferenceStatus | Unset):
    """

    price_ada: float | None | Unset = UNSET
    candle_start_epoch_sec: int | None | Unset = UNSET
    candle_end_epoch_sec: int | None | Unset = UNSET
    status: MarketDataReferenceStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price_ada: float | None | Unset
        if isinstance(self.price_ada, Unset):
            price_ada = UNSET
        else:
            price_ada = self.price_ada

        candle_start_epoch_sec: int | None | Unset
        if isinstance(self.candle_start_epoch_sec, Unset):
            candle_start_epoch_sec = UNSET
        else:
            candle_start_epoch_sec = self.candle_start_epoch_sec

        candle_end_epoch_sec: int | None | Unset
        if isinstance(self.candle_end_epoch_sec, Unset):
            candle_end_epoch_sec = UNSET
        else:
            candle_end_epoch_sec = self.candle_end_epoch_sec

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if price_ada is not UNSET:
            field_dict["priceAda"] = price_ada
        if candle_start_epoch_sec is not UNSET:
            field_dict["candleStartEpochSec"] = candle_start_epoch_sec
        if candle_end_epoch_sec is not UNSET:
            field_dict["candleEndEpochSec"] = candle_end_epoch_sec
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_ada = _parse_price_ada(d.pop("priceAda", UNSET))

        def _parse_candle_start_epoch_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        candle_start_epoch_sec = _parse_candle_start_epoch_sec(d.pop("candleStartEpochSec", UNSET))

        def _parse_candle_end_epoch_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        candle_end_epoch_sec = _parse_candle_end_epoch_sec(d.pop("candleEndEpochSec", UNSET))

        _status = d.pop("status", UNSET)
        status: MarketDataReferenceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = MarketDataReferenceStatus(_status)

        market_data_reference = cls(
            price_ada=price_ada,
            candle_start_epoch_sec=candle_start_epoch_sec,
            candle_end_epoch_sec=candle_end_epoch_sec,
            status=status,
        )

        market_data_reference.additional_properties = d
        return market_data_reference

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
