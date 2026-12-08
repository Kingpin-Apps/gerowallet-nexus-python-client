from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_features_history import MarketDataFeaturesHistory
from ..models.market_data_features_holdings import MarketDataFeaturesHoldings
from ..models.market_data_features_pnl import MarketDataFeaturesPnl
from ..models.market_data_features_trades import MarketDataFeaturesTrades
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataFeatures")


@_attrs_define
class MarketDataFeatures:
    """Per endpoint. AVAILABLE: answers now (a first trades, history or P&L call can still answer 202 while older history
    is fetched; see backfill). PREPARING: answers 202 until older history is fetched. NOT_AVAILABLE: answers 422
    WALLET_TOO_LARGE.

        Attributes:
            holdings (MarketDataFeaturesHoldings | Unset):
            trades (MarketDataFeaturesTrades | Unset):
            pnl (MarketDataFeaturesPnl | Unset):
            history (MarketDataFeaturesHistory | Unset):
    """

    holdings: MarketDataFeaturesHoldings | Unset = UNSET
    trades: MarketDataFeaturesTrades | Unset = UNSET
    pnl: MarketDataFeaturesPnl | Unset = UNSET
    history: MarketDataFeaturesHistory | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        holdings: str | Unset = UNSET
        if not isinstance(self.holdings, Unset):
            holdings = self.holdings.value

        trades: str | Unset = UNSET
        if not isinstance(self.trades, Unset):
            trades = self.trades.value

        pnl: str | Unset = UNSET
        if not isinstance(self.pnl, Unset):
            pnl = self.pnl.value

        history: str | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = self.history.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if holdings is not UNSET:
            field_dict["holdings"] = holdings
        if trades is not UNSET:
            field_dict["trades"] = trades
        if pnl is not UNSET:
            field_dict["pnl"] = pnl
        if history is not UNSET:
            field_dict["history"] = history

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _holdings = d.pop("holdings", UNSET)
        holdings: MarketDataFeaturesHoldings | Unset
        if isinstance(_holdings, Unset):
            holdings = UNSET
        else:
            holdings = MarketDataFeaturesHoldings(_holdings)

        _trades = d.pop("trades", UNSET)
        trades: MarketDataFeaturesTrades | Unset
        if isinstance(_trades, Unset):
            trades = UNSET
        else:
            trades = MarketDataFeaturesTrades(_trades)

        _pnl = d.pop("pnl", UNSET)
        pnl: MarketDataFeaturesPnl | Unset
        if isinstance(_pnl, Unset):
            pnl = UNSET
        else:
            pnl = MarketDataFeaturesPnl(_pnl)

        _history = d.pop("history", UNSET)
        history: MarketDataFeaturesHistory | Unset
        if isinstance(_history, Unset):
            history = UNSET
        else:
            history = MarketDataFeaturesHistory(_history)

        market_data_features = cls(
            holdings=holdings,
            trades=trades,
            pnl=pnl,
            history=history,
        )

        market_data_features.additional_properties = d
        return market_data_features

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
