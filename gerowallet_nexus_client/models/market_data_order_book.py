from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        pool_id (None | str | Unset):
        dex (None | str | Unset):
        token_a (None | str | Unset):
        token_b (None | str | Unset):
        current_price (float | None | Unset):
        tvl_ada (float | None | Unset):
        bids (list[MarketDataOrderBookLevel] | None | Unset):
        asks (list[MarketDataOrderBookLevel] | None | Unset):
    """

    pool_id: None | str | Unset = UNSET
    dex: None | str | Unset = UNSET
    token_a: None | str | Unset = UNSET
    token_b: None | str | Unset = UNSET
    current_price: float | None | Unset = UNSET
    tvl_ada: float | None | Unset = UNSET
    bids: list[MarketDataOrderBookLevel] | None | Unset = UNSET
    asks: list[MarketDataOrderBookLevel] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        token_a: None | str | Unset
        if isinstance(self.token_a, Unset):
            token_a = UNSET
        else:
            token_a = self.token_a

        token_b: None | str | Unset
        if isinstance(self.token_b, Unset):
            token_b = UNSET
        else:
            token_b = self.token_b

        current_price: float | None | Unset
        if isinstance(self.current_price, Unset):
            current_price = UNSET
        else:
            current_price = self.current_price

        tvl_ada: float | None | Unset
        if isinstance(self.tvl_ada, Unset):
            tvl_ada = UNSET
        else:
            tvl_ada = self.tvl_ada

        bids: list[dict[str, Any]] | None | Unset
        if isinstance(self.bids, Unset):
            bids = UNSET
        elif isinstance(self.bids, list):
            bids = []
            for bids_type_0_item_data in self.bids:
                bids_type_0_item = bids_type_0_item_data.to_dict()
                bids.append(bids_type_0_item)

        else:
            bids = self.bids

        asks: list[dict[str, Any]] | None | Unset
        if isinstance(self.asks, Unset):
            asks = UNSET
        elif isinstance(self.asks, list):
            asks = []
            for asks_type_0_item_data in self.asks:
                asks_type_0_item = asks_type_0_item_data.to_dict()
                asks.append(asks_type_0_item)

        else:
            asks = self.asks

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

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_token_a(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_a = _parse_token_a(d.pop("tokenA", UNSET))

        def _parse_token_b(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_b = _parse_token_b(d.pop("tokenB", UNSET))

        def _parse_current_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_price = _parse_current_price(d.pop("currentPrice", UNSET))

        def _parse_tvl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tvl_ada = _parse_tvl_ada(d.pop("tvlAda", UNSET))

        def _parse_bids(data: object) -> list[MarketDataOrderBookLevel] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                bids_type_0 = []
                _bids_type_0 = data
                for bids_type_0_item_data in _bids_type_0:
                    bids_type_0_item = MarketDataOrderBookLevel.from_dict(bids_type_0_item_data)

                    bids_type_0.append(bids_type_0_item)

                return bids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataOrderBookLevel] | None | Unset, data)

        bids = _parse_bids(d.pop("bids", UNSET))

        def _parse_asks(data: object) -> list[MarketDataOrderBookLevel] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                asks_type_0 = []
                _asks_type_0 = data
                for asks_type_0_item_data in _asks_type_0:
                    asks_type_0_item = MarketDataOrderBookLevel.from_dict(asks_type_0_item_data)

                    asks_type_0.append(asks_type_0_item)

                return asks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataOrderBookLevel] | None | Unset, data)

        asks = _parse_asks(d.pop("asks", UNSET))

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
