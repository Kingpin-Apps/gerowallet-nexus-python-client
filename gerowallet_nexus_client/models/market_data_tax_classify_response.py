from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_wallet_trade import MarketDataWalletTrade
    from ..models.market_data_wallet_trades_coverage import MarketDataWalletTradesCoverage


T = TypeVar("T", bound="MarketDataTaxClassifyResponse")


@_attrs_define
class MarketDataTaxClassifyResponse:
    """
    Attributes:
        stake_address (str | Unset):
        indexed_from (int | Unset):
        rule_version (int | Unset):
        trades (list[MarketDataWalletTrade] | Unset):
        coverage (MarketDataWalletTradesCoverage | Unset): What the list includes and what it deliberately leaves out.
            The same on every page.
    """

    stake_address: str | Unset = UNSET
    indexed_from: int | Unset = UNSET
    rule_version: int | Unset = UNSET
    trades: list[MarketDataWalletTrade] | Unset = UNSET
    coverage: MarketDataWalletTradesCoverage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        indexed_from = self.indexed_from

        rule_version = self.rule_version

        trades: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.trades, Unset):
            trades = []
            for trades_item_data in self.trades:
                trades_item = trades_item_data.to_dict()
                trades.append(trades_item)

        coverage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coverage, Unset):
            coverage = self.coverage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if indexed_from is not UNSET:
            field_dict["indexedFrom"] = indexed_from
        if rule_version is not UNSET:
            field_dict["ruleVersion"] = rule_version
        if trades is not UNSET:
            field_dict["trades"] = trades
        if coverage is not UNSET:
            field_dict["coverage"] = coverage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_wallet_trade import MarketDataWalletTrade
        from ..models.market_data_wallet_trades_coverage import MarketDataWalletTradesCoverage

        d = dict(src_dict)
        stake_address = d.pop("stakeAddress", UNSET)

        indexed_from = d.pop("indexedFrom", UNSET)

        rule_version = d.pop("ruleVersion", UNSET)

        _trades = d.pop("trades", UNSET)
        trades: list[MarketDataWalletTrade] | Unset = UNSET
        if _trades is not UNSET:
            trades = []
            for trades_item_data in _trades:
                trades_item = MarketDataWalletTrade.from_dict(trades_item_data)

                trades.append(trades_item)

        _coverage = d.pop("coverage", UNSET)
        coverage: MarketDataWalletTradesCoverage | Unset
        if isinstance(_coverage, Unset):
            coverage = UNSET
        else:
            coverage = MarketDataWalletTradesCoverage.from_dict(_coverage)

        market_data_tax_classify_response = cls(
            stake_address=stake_address,
            indexed_from=indexed_from,
            rule_version=rule_version,
            trades=trades,
            coverage=coverage,
        )

        market_data_tax_classify_response.additional_properties = d
        return market_data_tax_classify_response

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
