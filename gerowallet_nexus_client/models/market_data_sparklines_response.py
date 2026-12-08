from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_sparklines_response_data import MarketDataSparklinesResponseData


T = TypeVar("T", bound="MarketDataSparklinesResponse")


@_attrs_define
class MarketDataSparklinesResponse:
    """
    Attributes:
        window (str | Unset):
        points (int | Unset):
        data (MarketDataSparklinesResponseData | Unset):
    """

    window: str | Unset = UNSET
    points: int | Unset = UNSET
    data: MarketDataSparklinesResponseData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window = self.window

        points = self.points

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if window is not UNSET:
            field_dict["window"] = window
        if points is not UNSET:
            field_dict["points"] = points
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_sparklines_response_data import MarketDataSparklinesResponseData

        d = dict(src_dict)
        window = d.pop("window", UNSET)

        points = d.pop("points", UNSET)

        _data = d.pop("data", UNSET)
        data: MarketDataSparklinesResponseData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = MarketDataSparklinesResponseData.from_dict(_data)

        market_data_sparklines_response = cls(
            window=window,
            points=points,
            data=data,
        )

        market_data_sparklines_response.additional_properties = d
        return market_data_sparklines_response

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
