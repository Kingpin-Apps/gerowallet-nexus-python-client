from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        id (int | Unset):
        tx_hash (str | Unset):
        asset_id (str | Unset):
        dex (str | Unset):
        type_ (str | Unset):
        price_ada (float | Unset):
        volume_ada (float | Unset):
        slot (int | Unset):
        block_time (int | Unset):
        aggregator (str | Unset):
        split_swap (bool | Unset):
        status (str | Unset):
        owner_pkh (str | Unset):
        arbitrage (bool | Unset):
        price_basis (MarketDataSwapHistoryPriceBasis | Unset):
        pool_tvl_ada (float | Unset):
        pool_id (str | Unset):
        offer_asset_id (str | Unset):
        request_asset_id (str | Unset):
        offer_amount (str | Unset):
        request_amount (str | Unset):
        offer_ticker (str | Unset):
        request_ticker (str | Unset):
        offer_decimals (int | Unset):
        request_decimals (int | Unset):
        trader (MarketDataSwapTrader | Unset):
        recipient (MarketDataSwapTrader | Unset):
        attribution (str | Unset):
        attribution_reason (str | Unset):
    """

    id: int | Unset = UNSET
    tx_hash: str | Unset = UNSET
    asset_id: str | Unset = UNSET
    dex: str | Unset = UNSET
    type_: str | Unset = UNSET
    price_ada: float | Unset = UNSET
    volume_ada: float | Unset = UNSET
    slot: int | Unset = UNSET
    block_time: int | Unset = UNSET
    aggregator: str | Unset = UNSET
    split_swap: bool | Unset = UNSET
    status: str | Unset = UNSET
    owner_pkh: str | Unset = UNSET
    arbitrage: bool | Unset = UNSET
    price_basis: MarketDataSwapHistoryPriceBasis | Unset = UNSET
    pool_tvl_ada: float | Unset = UNSET
    pool_id: str | Unset = UNSET
    offer_asset_id: str | Unset = UNSET
    request_asset_id: str | Unset = UNSET
    offer_amount: str | Unset = UNSET
    request_amount: str | Unset = UNSET
    offer_ticker: str | Unset = UNSET
    request_ticker: str | Unset = UNSET
    offer_decimals: int | Unset = UNSET
    request_decimals: int | Unset = UNSET
    trader: MarketDataSwapTrader | Unset = UNSET
    recipient: MarketDataSwapTrader | Unset = UNSET
    attribution: str | Unset = UNSET
    attribution_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tx_hash = self.tx_hash

        asset_id = self.asset_id

        dex = self.dex

        type_ = self.type_

        price_ada = self.price_ada

        volume_ada = self.volume_ada

        slot = self.slot

        block_time = self.block_time

        aggregator = self.aggregator

        split_swap = self.split_swap

        status = self.status

        owner_pkh = self.owner_pkh

        arbitrage = self.arbitrage

        price_basis: str | Unset = UNSET
        if not isinstance(self.price_basis, Unset):
            price_basis = self.price_basis.value

        pool_tvl_ada = self.pool_tvl_ada

        pool_id = self.pool_id

        offer_asset_id = self.offer_asset_id

        request_asset_id = self.request_asset_id

        offer_amount = self.offer_amount

        request_amount = self.request_amount

        offer_ticker = self.offer_ticker

        request_ticker = self.request_ticker

        offer_decimals = self.offer_decimals

        request_decimals = self.request_decimals

        trader: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trader, Unset):
            trader = self.trader.to_dict()

        recipient: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipient, Unset):
            recipient = self.recipient.to_dict()

        attribution = self.attribution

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
        id = d.pop("id", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        asset_id = d.pop("assetId", UNSET)

        dex = d.pop("dex", UNSET)

        type_ = d.pop("type", UNSET)

        price_ada = d.pop("priceAda", UNSET)

        volume_ada = d.pop("volumeAda", UNSET)

        slot = d.pop("slot", UNSET)

        block_time = d.pop("blockTime", UNSET)

        aggregator = d.pop("aggregator", UNSET)

        split_swap = d.pop("splitSwap", UNSET)

        status = d.pop("status", UNSET)

        owner_pkh = d.pop("ownerPkh", UNSET)

        arbitrage = d.pop("arbitrage", UNSET)

        _price_basis = d.pop("priceBasis", UNSET)
        price_basis: MarketDataSwapHistoryPriceBasis | Unset
        if isinstance(_price_basis, Unset):
            price_basis = UNSET
        else:
            price_basis = MarketDataSwapHistoryPriceBasis(_price_basis)

        pool_tvl_ada = d.pop("poolTvlAda", UNSET)

        pool_id = d.pop("poolId", UNSET)

        offer_asset_id = d.pop("offerAssetId", UNSET)

        request_asset_id = d.pop("requestAssetId", UNSET)

        offer_amount = d.pop("offerAmount", UNSET)

        request_amount = d.pop("requestAmount", UNSET)

        offer_ticker = d.pop("offerTicker", UNSET)

        request_ticker = d.pop("requestTicker", UNSET)

        offer_decimals = d.pop("offerDecimals", UNSET)

        request_decimals = d.pop("requestDecimals", UNSET)

        _trader = d.pop("trader", UNSET)
        trader: MarketDataSwapTrader | Unset
        if isinstance(_trader, Unset):
            trader = UNSET
        else:
            trader = MarketDataSwapTrader.from_dict(_trader)

        _recipient = d.pop("recipient", UNSET)
        recipient: MarketDataSwapTrader | Unset
        if isinstance(_recipient, Unset):
            recipient = UNSET
        else:
            recipient = MarketDataSwapTrader.from_dict(_recipient)

        attribution = d.pop("attribution", UNSET)

        attribution_reason = d.pop("attributionReason", UNSET)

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
