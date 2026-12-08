from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_swap_history_price_basis import MarketDataSwapHistoryPriceBasis
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_swap_trader import MarketDataSwapTrader


T = TypeVar("T", bound="MarketDataSwapHistory")


@_attrs_define
class MarketDataSwapHistory:
    """
    Attributes:
        id (int | None | Unset):
        tx_hash (None | str | Unset):
        asset_id (None | str | Unset):
        dex (None | str | Unset):
        type_ (None | str | Unset):
        price_ada (float | None | Unset):
        volume_ada (float | None | Unset):
        slot (int | None | Unset):
        block_time (int | None | Unset):
        aggregator (None | str | Unset):
        split_swap (bool | None | Unset):
        status (None | str | Unset):
        owner_pkh (None | str | Unset):
        arbitrage (bool | None | Unset):
        price_basis (MarketDataSwapHistoryPriceBasis | Unset):
        pool_tvl_ada (float | None | Unset):
        pool_id (None | str | Unset):
        offer_asset_id (None | str | Unset):
        request_asset_id (None | str | Unset):
        offer_amount (None | str | Unset):
        request_amount (None | str | Unset):
        offer_ticker (None | str | Unset):
        request_ticker (None | str | Unset):
        offer_decimals (int | None | Unset):
        request_decimals (int | None | Unset):
        trader (MarketDataSwapTrader | None | Unset):
        recipient (MarketDataSwapTrader | None | Unset):
        attribution (None | str | Unset):
        attribution_reason (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    asset_id: None | str | Unset = UNSET
    dex: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    price_ada: float | None | Unset = UNSET
    volume_ada: float | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    aggregator: None | str | Unset = UNSET
    split_swap: bool | None | Unset = UNSET
    status: None | str | Unset = UNSET
    owner_pkh: None | str | Unset = UNSET
    arbitrage: bool | None | Unset = UNSET
    price_basis: MarketDataSwapHistoryPriceBasis | Unset = UNSET
    pool_tvl_ada: float | None | Unset = UNSET
    pool_id: None | str | Unset = UNSET
    offer_asset_id: None | str | Unset = UNSET
    request_asset_id: None | str | Unset = UNSET
    offer_amount: None | str | Unset = UNSET
    request_amount: None | str | Unset = UNSET
    offer_ticker: None | str | Unset = UNSET
    request_ticker: None | str | Unset = UNSET
    offer_decimals: int | None | Unset = UNSET
    request_decimals: int | None | Unset = UNSET
    trader: MarketDataSwapTrader | None | Unset = UNSET
    recipient: MarketDataSwapTrader | None | Unset = UNSET
    attribution: None | str | Unset = UNSET
    attribution_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_swap_trader import MarketDataSwapTrader

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        else:
            asset_id = self.asset_id

        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        price_ada: float | None | Unset
        if isinstance(self.price_ada, Unset):
            price_ada = UNSET
        else:
            price_ada = self.price_ada

        volume_ada: float | None | Unset
        if isinstance(self.volume_ada, Unset):
            volume_ada = UNSET
        else:
            volume_ada = self.volume_ada

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        aggregator: None | str | Unset
        if isinstance(self.aggregator, Unset):
            aggregator = UNSET
        else:
            aggregator = self.aggregator

        split_swap: bool | None | Unset
        if isinstance(self.split_swap, Unset):
            split_swap = UNSET
        else:
            split_swap = self.split_swap

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        owner_pkh: None | str | Unset
        if isinstance(self.owner_pkh, Unset):
            owner_pkh = UNSET
        else:
            owner_pkh = self.owner_pkh

        arbitrage: bool | None | Unset
        if isinstance(self.arbitrage, Unset):
            arbitrage = UNSET
        else:
            arbitrage = self.arbitrage

        price_basis: str | Unset = UNSET
        if not isinstance(self.price_basis, Unset):
            price_basis = self.price_basis.value

        pool_tvl_ada: float | None | Unset
        if isinstance(self.pool_tvl_ada, Unset):
            pool_tvl_ada = UNSET
        else:
            pool_tvl_ada = self.pool_tvl_ada

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        offer_asset_id: None | str | Unset
        if isinstance(self.offer_asset_id, Unset):
            offer_asset_id = UNSET
        else:
            offer_asset_id = self.offer_asset_id

        request_asset_id: None | str | Unset
        if isinstance(self.request_asset_id, Unset):
            request_asset_id = UNSET
        else:
            request_asset_id = self.request_asset_id

        offer_amount: None | str | Unset
        if isinstance(self.offer_amount, Unset):
            offer_amount = UNSET
        else:
            offer_amount = self.offer_amount

        request_amount: None | str | Unset
        if isinstance(self.request_amount, Unset):
            request_amount = UNSET
        else:
            request_amount = self.request_amount

        offer_ticker: None | str | Unset
        if isinstance(self.offer_ticker, Unset):
            offer_ticker = UNSET
        else:
            offer_ticker = self.offer_ticker

        request_ticker: None | str | Unset
        if isinstance(self.request_ticker, Unset):
            request_ticker = UNSET
        else:
            request_ticker = self.request_ticker

        offer_decimals: int | None | Unset
        if isinstance(self.offer_decimals, Unset):
            offer_decimals = UNSET
        else:
            offer_decimals = self.offer_decimals

        request_decimals: int | None | Unset
        if isinstance(self.request_decimals, Unset):
            request_decimals = UNSET
        else:
            request_decimals = self.request_decimals

        trader: dict[str, Any] | None | Unset
        if isinstance(self.trader, Unset):
            trader = UNSET
        elif isinstance(self.trader, MarketDataSwapTrader):
            trader = self.trader.to_dict()
        else:
            trader = self.trader

        recipient: dict[str, Any] | None | Unset
        if isinstance(self.recipient, Unset):
            recipient = UNSET
        elif isinstance(self.recipient, MarketDataSwapTrader):
            recipient = self.recipient.to_dict()
        else:
            recipient = self.recipient

        attribution: None | str | Unset
        if isinstance(self.attribution, Unset):
            attribution = UNSET
        else:
            attribution = self.attribution

        attribution_reason: None | str | Unset
        if isinstance(self.attribution_reason, Unset):
            attribution_reason = UNSET
        else:
            attribution_reason = self.attribution_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if dex is not UNSET:
            field_dict["dex"] = dex
        if type_ is not UNSET:
            field_dict["type"] = type_
        if price_ada is not UNSET:
            field_dict["priceAda"] = price_ada
        if volume_ada is not UNSET:
            field_dict["volumeAda"] = volume_ada
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if aggregator is not UNSET:
            field_dict["aggregator"] = aggregator
        if split_swap is not UNSET:
            field_dict["splitSwap"] = split_swap
        if status is not UNSET:
            field_dict["status"] = status
        if owner_pkh is not UNSET:
            field_dict["ownerPkh"] = owner_pkh
        if arbitrage is not UNSET:
            field_dict["arbitrage"] = arbitrage
        if price_basis is not UNSET:
            field_dict["priceBasis"] = price_basis
        if pool_tvl_ada is not UNSET:
            field_dict["poolTvlAda"] = pool_tvl_ada
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if offer_asset_id is not UNSET:
            field_dict["offerAssetId"] = offer_asset_id
        if request_asset_id is not UNSET:
            field_dict["requestAssetId"] = request_asset_id
        if offer_amount is not UNSET:
            field_dict["offerAmount"] = offer_amount
        if request_amount is not UNSET:
            field_dict["requestAmount"] = request_amount
        if offer_ticker is not UNSET:
            field_dict["offerTicker"] = offer_ticker
        if request_ticker is not UNSET:
            field_dict["requestTicker"] = request_ticker
        if offer_decimals is not UNSET:
            field_dict["offerDecimals"] = offer_decimals
        if request_decimals is not UNSET:
            field_dict["requestDecimals"] = request_decimals
        if trader is not UNSET:
            field_dict["trader"] = trader
        if recipient is not UNSET:
            field_dict["recipient"] = recipient
        if attribution is not UNSET:
            field_dict["attribution"] = attribution
        if attribution_reason is not UNSET:
            field_dict["attributionReason"] = attribution_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_swap_trader import MarketDataSwapTrader

        d = dict(src_dict)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_id = _parse_asset_id(d.pop("assetId", UNSET))

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_ada = _parse_price_ada(d.pop("priceAda", UNSET))

        def _parse_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume_ada = _parse_volume_ada(d.pop("volumeAda", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_aggregator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aggregator = _parse_aggregator(d.pop("aggregator", UNSET))

        def _parse_split_swap(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        split_swap = _parse_split_swap(d.pop("splitSwap", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_owner_pkh(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_pkh = _parse_owner_pkh(d.pop("ownerPkh", UNSET))

        def _parse_arbitrage(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        arbitrage = _parse_arbitrage(d.pop("arbitrage", UNSET))

        _price_basis = d.pop("priceBasis", UNSET)
        price_basis: MarketDataSwapHistoryPriceBasis | Unset
        if isinstance(_price_basis, Unset):
            price_basis = UNSET
        else:
            price_basis = MarketDataSwapHistoryPriceBasis(_price_basis)

        def _parse_pool_tvl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pool_tvl_ada = _parse_pool_tvl_ada(d.pop("poolTvlAda", UNSET))

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_offer_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_asset_id = _parse_offer_asset_id(d.pop("offerAssetId", UNSET))

        def _parse_request_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        request_asset_id = _parse_request_asset_id(d.pop("requestAssetId", UNSET))

        def _parse_offer_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_amount = _parse_offer_amount(d.pop("offerAmount", UNSET))

        def _parse_request_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        request_amount = _parse_request_amount(d.pop("requestAmount", UNSET))

        def _parse_offer_ticker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_ticker = _parse_offer_ticker(d.pop("offerTicker", UNSET))

        def _parse_request_ticker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        request_ticker = _parse_request_ticker(d.pop("requestTicker", UNSET))

        def _parse_offer_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offer_decimals = _parse_offer_decimals(d.pop("offerDecimals", UNSET))

        def _parse_request_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        request_decimals = _parse_request_decimals(d.pop("requestDecimals", UNSET))

        def _parse_trader(data: object) -> MarketDataSwapTrader | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trader_type_0 = MarketDataSwapTrader.from_dict(data)

                return trader_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataSwapTrader | None | Unset, data)

        trader = _parse_trader(d.pop("trader", UNSET))

        def _parse_recipient(data: object) -> MarketDataSwapTrader | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recipient_type_0 = MarketDataSwapTrader.from_dict(data)

                return recipient_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataSwapTrader | None | Unset, data)

        recipient = _parse_recipient(d.pop("recipient", UNSET))

        def _parse_attribution(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attribution = _parse_attribution(d.pop("attribution", UNSET))

        def _parse_attribution_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attribution_reason = _parse_attribution_reason(d.pop("attributionReason", UNSET))

        market_data_swap_history = cls(
            id=id,
            tx_hash=tx_hash,
            asset_id=asset_id,
            dex=dex,
            type_=type_,
            price_ada=price_ada,
            volume_ada=volume_ada,
            slot=slot,
            block_time=block_time,
            aggregator=aggregator,
            split_swap=split_swap,
            status=status,
            owner_pkh=owner_pkh,
            arbitrage=arbitrage,
            price_basis=price_basis,
            pool_tvl_ada=pool_tvl_ada,
            pool_id=pool_id,
            offer_asset_id=offer_asset_id,
            request_asset_id=request_asset_id,
            offer_amount=offer_amount,
            request_amount=request_amount,
            offer_ticker=offer_ticker,
            request_ticker=request_ticker,
            offer_decimals=offer_decimals,
            request_decimals=request_decimals,
            trader=trader,
            recipient=recipient,
            attribution=attribution,
            attribution_reason=attribution_reason,
        )

        market_data_swap_history.additional_properties = d
        return market_data_swap_history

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
