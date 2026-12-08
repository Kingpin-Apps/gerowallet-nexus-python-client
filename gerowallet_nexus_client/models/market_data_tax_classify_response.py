from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        stake_address (None | str | Unset):
        indexed_from (int | None | Unset):
        rule_version (int | None | Unset):
        trades (list[MarketDataWalletTrade] | None | Unset):
        coverage (MarketDataWalletTradesCoverage | None | Unset):
    """

    stake_address: None | str | Unset = UNSET
    indexed_from: int | None | Unset = UNSET
    rule_version: int | None | Unset = UNSET
    trades: list[MarketDataWalletTrade] | None | Unset = UNSET
    coverage: MarketDataWalletTradesCoverage | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_wallet_trades_coverage import MarketDataWalletTradesCoverage

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        indexed_from: int | None | Unset
        if isinstance(self.indexed_from, Unset):
            indexed_from = UNSET
        else:
            indexed_from = self.indexed_from

        rule_version: int | None | Unset
        if isinstance(self.rule_version, Unset):
            rule_version = UNSET
        else:
            rule_version = self.rule_version

        trades: list[dict[str, Any]] | None | Unset
        if isinstance(self.trades, Unset):
            trades = UNSET
        elif isinstance(self.trades, list):
            trades = []
            for trades_type_0_item_data in self.trades:
                trades_type_0_item = trades_type_0_item_data.to_dict()
                trades.append(trades_type_0_item)

        else:
            trades = self.trades

        coverage: dict[str, Any] | None | Unset
        if isinstance(self.coverage, Unset):
            coverage = UNSET
        elif isinstance(self.coverage, MarketDataWalletTradesCoverage):
            coverage = self.coverage.to_dict()
        else:
            coverage = self.coverage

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

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_indexed_from(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        indexed_from = _parse_indexed_from(d.pop("indexedFrom", UNSET))

        def _parse_rule_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rule_version = _parse_rule_version(d.pop("ruleVersion", UNSET))

        def _parse_trades(data: object) -> list[MarketDataWalletTrade] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                trades_type_0 = []
                _trades_type_0 = data
                for trades_type_0_item_data in _trades_type_0:
                    trades_type_0_item = MarketDataWalletTrade.from_dict(trades_type_0_item_data)

                    trades_type_0.append(trades_type_0_item)

                return trades_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataWalletTrade] | None | Unset, data)

        trades = _parse_trades(d.pop("trades", UNSET))

        def _parse_coverage(data: object) -> MarketDataWalletTradesCoverage | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                coverage_type_0 = MarketDataWalletTradesCoverage.from_dict(data)

                return coverage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataWalletTradesCoverage | None | Unset, data)

        coverage = _parse_coverage(d.pop("coverage", UNSET))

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
