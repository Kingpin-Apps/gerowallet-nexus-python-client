from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_scan import MarketDataScan
    from ..models.market_data_wallet_trade import MarketDataWalletTrade
    from ..models.market_data_wallet_trades_coverage import MarketDataWalletTradesCoverage


T = TypeVar("T", bound="MarketDataWalletTradesPage")


@_attrs_define
class MarketDataWalletTradesPage:
    """One page of the wallet's trades of one token against ADA.

    Attributes:
        stake_address (str | Unset):
        computed_at (int | Unset): When the list was computed, unix seconds. Pages of one list share it. For a WINDOWED
            scan, when this page was read.
        indexed_from (int | Unset): Start of the indexer's own history, unix seconds. Before it, direct pool swaps are
            not listed (see coverage).
        items (list[MarketDataWalletTrade] | Unset):
        next_cursor (str | Unset): Opaque cursor for the next page, null on the last page.
        coverage (MarketDataWalletTradesCoverage | Unset): What the list includes and what it deliberately leaves out.
            The same on every page.
        scan (MarketDataScan | Unset): How the page was read.
    """

    stake_address: str | Unset = UNSET
    computed_at: int | Unset = UNSET
    indexed_from: int | Unset = UNSET
    items: list[MarketDataWalletTrade] | Unset = UNSET
    next_cursor: str | Unset = UNSET
    coverage: MarketDataWalletTradesCoverage | Unset = UNSET
    scan: MarketDataScan | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        computed_at = self.computed_at

        indexed_from = self.indexed_from

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        next_cursor = self.next_cursor

        coverage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coverage, Unset):
            coverage = self.coverage.to_dict()

        scan: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scan, Unset):
            scan = self.scan.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if computed_at is not UNSET:
            field_dict["computedAt"] = computed_at
        if indexed_from is not UNSET:
            field_dict["indexedFrom"] = indexed_from
        if items is not UNSET:
            field_dict["items"] = items
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if scan is not UNSET:
            field_dict["scan"] = scan

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_scan import MarketDataScan
        from ..models.market_data_wallet_trade import MarketDataWalletTrade
        from ..models.market_data_wallet_trades_coverage import MarketDataWalletTradesCoverage

        d = dict(src_dict)
        stake_address = d.pop("stakeAddress", UNSET)

        computed_at = d.pop("computedAt", UNSET)

        indexed_from = d.pop("indexedFrom", UNSET)

        _items = d.pop("items", UNSET)
        items: list[MarketDataWalletTrade] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = MarketDataWalletTrade.from_dict(items_item_data)

                items.append(items_item)

        next_cursor = d.pop("nextCursor", UNSET)

        _coverage = d.pop("coverage", UNSET)
        coverage: MarketDataWalletTradesCoverage | Unset
        if isinstance(_coverage, Unset):
            coverage = UNSET
        else:
            coverage = MarketDataWalletTradesCoverage.from_dict(_coverage)

        _scan = d.pop("scan", UNSET)
        scan: MarketDataScan | Unset
        if isinstance(_scan, Unset):
            scan = UNSET
        else:
            scan = MarketDataScan.from_dict(_scan)

        market_data_wallet_trades_page = cls(
            stake_address=stake_address,
            computed_at=computed_at,
            indexed_from=indexed_from,
            items=items,
            next_cursor=next_cursor,
            coverage=coverage,
            scan=scan,
        )

        market_data_wallet_trades_page.additional_properties = d
        return market_data_wallet_trades_page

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
