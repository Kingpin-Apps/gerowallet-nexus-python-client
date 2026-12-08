from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        stake_address (None | str | Unset):
        computed_at (int | None | Unset): When the list was computed, unix seconds. Pages of one list share it. For a
            WINDOWED scan, when this page was read.
        indexed_from (int | None | Unset): Start of the indexer's own history, unix seconds. Before it, direct pool
            swaps are not listed (see coverage).
        items (list[MarketDataWalletTrade] | None | Unset):
        next_cursor (None | str | Unset): Opaque cursor for the next page, null on the last page.
        coverage (MarketDataWalletTradesCoverage | None | Unset):
        scan (MarketDataScan | None | Unset):
    """

    stake_address: None | str | Unset = UNSET
    computed_at: int | None | Unset = UNSET
    indexed_from: int | None | Unset = UNSET
    items: list[MarketDataWalletTrade] | None | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    coverage: MarketDataWalletTradesCoverage | None | Unset = UNSET
    scan: MarketDataScan | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_scan import MarketDataScan
        from ..models.market_data_wallet_trades_coverage import MarketDataWalletTradesCoverage

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        computed_at: int | None | Unset
        if isinstance(self.computed_at, Unset):
            computed_at = UNSET
        else:
            computed_at = self.computed_at

        indexed_from: int | None | Unset
        if isinstance(self.indexed_from, Unset):
            indexed_from = UNSET
        else:
            indexed_from = self.indexed_from

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        coverage: dict[str, Any] | None | Unset
        if isinstance(self.coverage, Unset):
            coverage = UNSET
        elif isinstance(self.coverage, MarketDataWalletTradesCoverage):
            coverage = self.coverage.to_dict()
        else:
            coverage = self.coverage

        scan: dict[str, Any] | None | Unset
        if isinstance(self.scan, Unset):
            scan = UNSET
        elif isinstance(self.scan, MarketDataScan):
            scan = self.scan.to_dict()
        else:
            scan = self.scan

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

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_computed_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        computed_at = _parse_computed_at(d.pop("computedAt", UNSET))

        def _parse_indexed_from(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        indexed_from = _parse_indexed_from(d.pop("indexedFrom", UNSET))

        def _parse_items(data: object) -> list[MarketDataWalletTrade] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = MarketDataWalletTrade.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataWalletTrade] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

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

        def _parse_scan(data: object) -> MarketDataScan | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scan_type_0 = MarketDataScan.from_dict(data)

                return scan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataScan | None | Unset, data)

        scan = _parse_scan(d.pop("scan", UNSET))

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
