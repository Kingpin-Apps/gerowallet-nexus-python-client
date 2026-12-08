from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_order_book_level import MarketDataOrderBookLevel


T = TypeVar("T", bound="MarketDataOrderBook")


@_attrs_define
class MarketDataOrderBook:
    """
    Attributes:
        pool_id (str | Unset):
        dex (str | Unset):
        token_a (str | Unset):
        token_b (str | Unset):
        current_price (float | Unset):
        tvl_ada (float | Unset):
        bids (list[MarketDataOrderBookLevel] | Unset):
        asks (list[MarketDataOrderBookLevel] | Unset):
    """

    pool_id: str | Unset = UNSET
    dex: str | Unset = UNSET
    token_a: str | Unset = UNSET
    token_b: str | Unset = UNSET
    current_price: float | Unset = UNSET
    tvl_ada: float | Unset = UNSET
    bids: list[MarketDataOrderBookLevel] | Unset = UNSET
    asks: list[MarketDataOrderBookLevel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        dex = self.dex

        token_a = self.token_a

        token_b = self.token_b

        current_price = self.current_price

        tvl_ada = self.tvl_ada

        bids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bids, Unset):
            bids = []
            for bids_item_data in self.bids:
                bids_item = bids_item_data.to_dict()
                bids.append(bids_item)

        asks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.asks, Unset):
            asks = []
            for asks_item_data in self.asks:
                asks_item = asks_item_data.to_dict()
                asks.append(asks_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if dex is not UNSET:
            field_dict["dex"] = dex
        if token_a is not UNSET:
            field_dict["tokenA"] = token_a
        if token_b is not UNSET:
            field_dict["tokenB"] = token_b
        if current_price is not UNSET:
            field_dict["currentPrice"] = current_price
        if tvl_ada is not UNSET:
            field_dict["tvlAda"] = tvl_ada
        if bids is not UNSET:
            field_dict["bids"] = bids
        if asks is not UNSET:
            field_dict["asks"] = asks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_order_book_level import MarketDataOrderBookLevel

        d = dict(src_dict)
        pool_id = d.pop("poolId", UNSET)

        dex = d.pop("dex", UNSET)

        token_a = d.pop("tokenA", UNSET)

        token_b = d.pop("tokenB", UNSET)

        current_price = d.pop("currentPrice", UNSET)

        tvl_ada = d.pop("tvlAda", UNSET)

        _bids = d.pop("bids", UNSET)
        bids: list[MarketDataOrderBookLevel] | Unset = UNSET
        if _bids is not UNSET:
            bids = []
            for bids_item_data in _bids:
                bids_item = MarketDataOrderBookLevel.from_dict(bids_item_data)

                bids.append(bids_item)

        _asks = d.pop("asks", UNSET)
        asks: list[MarketDataOrderBookLevel] | Unset = UNSET
        if _asks is not UNSET:
            asks = []
            for asks_item_data in _asks:
                asks_item = MarketDataOrderBookLevel.from_dict(asks_item_data)

                asks.append(asks_item)

        market_data_order_book = cls(
            pool_id=pool_id,
            dex=dex,
            token_a=token_a,
            token_b=token_b,
            current_price=current_price,
            tvl_ada=tvl_ada,
            bids=bids,
            asks=asks,
        )

        market_data_order_book.additional_properties = d
        return market_data_order_book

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
