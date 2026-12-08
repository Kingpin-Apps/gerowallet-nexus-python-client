from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_asset_flow import MarketDataAssetFlow


T = TypeVar("T", bound="MarketDataFlowReport")


@_attrs_define
class MarketDataFlowReport:
    """
    Attributes:
        window (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        sort (str | Unset):
        total (MarketDataAssetFlow | Unset):
        tokens (list[MarketDataAssetFlow] | Unset):
    """

    window: str | Unset = UNSET
    from_: int | Unset = UNSET
    to: int | Unset = UNSET
    sort: str | Unset = UNSET
    total: MarketDataAssetFlow | Unset = UNSET
    tokens: list[MarketDataAssetFlow] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window = self.window

        from_ = self.from_

        to = self.to

        sort = self.sort

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()

        tokens: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tokens, Unset):
            tokens = []
            for tokens_item_data in self.tokens:
                tokens_item = tokens_item_data.to_dict()
                tokens.append(tokens_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if window is not UNSET:
            field_dict["window"] = window
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if sort is not UNSET:
            field_dict["sort"] = sort
        if total is not UNSET:
            field_dict["total"] = total
        if tokens is not UNSET:
            field_dict["tokens"] = tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_asset_flow import MarketDataAssetFlow

        d = dict(src_dict)
        window = d.pop("window", UNSET)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        sort = d.pop("sort", UNSET)

        _total = d.pop("total", UNSET)
        total: MarketDataAssetFlow | Unset
        if isinstance(_total, Unset):
            total = UNSET
        else:
            total = MarketDataAssetFlow.from_dict(_total)

        _tokens = d.pop("tokens", UNSET)
        tokens: list[MarketDataAssetFlow] | Unset = UNSET
        if _tokens is not UNSET:
            tokens = []
            for tokens_item_data in _tokens:
                tokens_item = MarketDataAssetFlow.from_dict(tokens_item_data)

                tokens.append(tokens_item)

        market_data_flow_report = cls(
            window=window,
            from_=from_,
            to=to,
            sort=sort,
            total=total,
            tokens=tokens,
        )

        market_data_flow_report.additional_properties = d
        return market_data_flow_report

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
