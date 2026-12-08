from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_wallet_trade_kind import MarketDataWalletTradeKind
from ..models.market_data_wallet_trade_pair import MarketDataWalletTradePair
from ..models.market_data_wallet_trade_side import MarketDataWalletTradeSide
from ..models.market_data_wallet_trade_status import MarketDataWalletTradeStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataWalletTrade")


@_attrs_define
class MarketDataWalletTrade:
    """One trade that settled in the wallet's own transaction: one token against ADA, or (unless includeTokenToToken=false)
    one token swapped for another.

        Attributes:
            tx_hash (None | str | Unset): The wallet tx in which the trade settled: the fill tx for an order, the swap tx
                for a direct swap.
            block_time (int | None | Unset): Block time of txHash, unix seconds.
            slot (int | None | Unset): Slot of txHash.
            side (MarketDataWalletTradeSide | Unset): BUY when the token came into the wallet, SELL when it left.
            unit (None | str | Unset): Token traded against ADA: policy id + asset name hex.
            ticker (None | str | Unset): Token ticker from token metadata.
            decimals (int | None | Unset): Token decimals from token metadata; 0 when unknown (as in the P&L). With 0 for a
                token that really has decimals, tokenAmount and priceAda are per RAW unit while marketPriceAda stays per whole
                token, so the two prices then differ by 10^decimals.
            token_amount_raw (None | str | Unset): Net token units that entered or left the wallet in txHash, raw integer,
                absolute.
            token_amount (None | str | Unset): tokenAmountRaw / 10^decimals, plain decimal.
            ada_amount_lovelace (None | str | Unset): Net lovelace the wallet paid (BUY) or received (SELL) in txHash,
                absolute. All-in: includes batcher and network fees as the wallet saw them. For a token-to-token swap (pair
                TOKEN): the fees the wallet paid, at most 10 ADA (a swap that also cost more ADA is not listed), possibly 0.
            price_ada (None | str | Unset): Effective price, ADA per whole token, fees included: adaAmount / tokenAmount.
                Per raw unit when decimals is 0 for a token whose decimals are unknown (see decimals). Null for a token-to-token
                swap (pair TOKEN): no ADA was exchanged.
            market_price_ada (None | str | Unset): Price of the executed indexed swap for txHash and unit, ADA per whole
                token. Pool level: in a batched tx it covers every order in the tx.
            status (MarketDataWalletTradeStatus | Unset): Always EXECUTED: the tx is on chain.
            kind (MarketDataWalletTradeKind | Unset): ORDER_FILL: a batcher or order book filled the wallet's own order.
                DIRECT_SWAP: the wallet's tx swapped against a pool or a resting order. LAUNCHPAD: a launchpad venue (bonding
                curve).
            venues (list[str] | None | Unset): Venues the trade went through: DEX names or SOLADA. More than one on a split
                route; empty only when enrichment was degraded.
            aggregator (None | str | Unset): Aggregator that routed the trade (DEXHUNTER, GERO, ...), when indexed.
            order_tx_hash (None | str | Unset): ORDER_FILL only: the tx that created the order UTxO the fill spent.
            order_output_index (int | None | Unset): ORDER_FILL only: output index of that order UTxO.
            order_block_time (int | None | Unset): ORDER_FILL only: block time of the order's placement, unix seconds.
            pair (MarketDataWalletTradePair | Unset): ADA: one token against ADA. TOKEN: a token-to-token swap that cost the
                wallet at most 10 ADA in fees, listed unless includeTokenToToken=false; unit is the token bought (side BUY),
                soldUnit the token given for it.
            sold_unit (None | str | Unset): Pair TOKEN only: the token given for unit, policy id + asset name hex.
            sold_ticker (None | str | Unset): Pair TOKEN only: soldUnit's ticker from token metadata.
            sold_decimals (int | None | Unset): Pair TOKEN only: soldUnit's decimals from token metadata; 0 when unknown.
            sold_amount_raw (None | str | Unset): Pair TOKEN only: net soldUnit units that left the wallet in txHash, raw
                integer, absolute.
            sold_amount (None | str | Unset): Pair TOKEN only: soldAmountRaw / 10^soldDecimals, plain decimal.
            placement_tx_hashes (list[str] | None | Unset): Relayed launchpad trades only (kind LAUNCHPAD, pair ADA): the
                wallet's own placement transactions, sorted. In each the wallet sent its payment (ADA for a BUY, the token for a
                SELL) to the launchpad's relayer, whose later transaction txHash settled it against the bonding curve and paid
                the wallet. The placements' flows are part of this row (adaAmountLovelace and tokenAmountRaw include them) and
                of no other row. Absent on every other row.
    """

    tx_hash: None | str | Unset = UNSET
    block_time: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    side: MarketDataWalletTradeSide | Unset = UNSET
    unit: None | str | Unset = UNSET
    ticker: None | str | Unset = UNSET
    decimals: int | None | Unset = UNSET
    token_amount_raw: None | str | Unset = UNSET
    token_amount: None | str | Unset = UNSET
    ada_amount_lovelace: None | str | Unset = UNSET
    price_ada: None | str | Unset = UNSET
    market_price_ada: None | str | Unset = UNSET
    status: MarketDataWalletTradeStatus | Unset = UNSET
    kind: MarketDataWalletTradeKind | Unset = UNSET
    venues: list[str] | None | Unset = UNSET
    aggregator: None | str | Unset = UNSET
    order_tx_hash: None | str | Unset = UNSET
    order_output_index: int | None | Unset = UNSET
    order_block_time: int | None | Unset = UNSET
    pair: MarketDataWalletTradePair | Unset = UNSET
    sold_unit: None | str | Unset = UNSET
    sold_ticker: None | str | Unset = UNSET
    sold_decimals: int | None | Unset = UNSET
    sold_amount_raw: None | str | Unset = UNSET
    sold_amount: None | str | Unset = UNSET
    placement_tx_hashes: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        ticker: None | str | Unset
        if isinstance(self.ticker, Unset):
            ticker = UNSET
        else:
            ticker = self.ticker

        decimals: int | None | Unset
        if isinstance(self.decimals, Unset):
            decimals = UNSET
        else:
            decimals = self.decimals

        token_amount_raw: None | str | Unset
        if isinstance(self.token_amount_raw, Unset):
            token_amount_raw = UNSET
        else:
            token_amount_raw = self.token_amount_raw

        token_amount: None | str | Unset
        if isinstance(self.token_amount, Unset):
            token_amount = UNSET
        else:
            token_amount = self.token_amount

        ada_amount_lovelace: None | str | Unset
        if isinstance(self.ada_amount_lovelace, Unset):
            ada_amount_lovelace = UNSET
        else:
            ada_amount_lovelace = self.ada_amount_lovelace

        price_ada: None | str | Unset
        if isinstance(self.price_ada, Unset):
            price_ada = UNSET
        else:
            price_ada = self.price_ada

        market_price_ada: None | str | Unset
        if isinstance(self.market_price_ada, Unset):
            market_price_ada = UNSET
        else:
            market_price_ada = self.market_price_ada

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        venues: list[str] | None | Unset
        if isinstance(self.venues, Unset):
            venues = UNSET
        elif isinstance(self.venues, list):
            venues = self.venues

        else:
            venues = self.venues

        aggregator: None | str | Unset
        if isinstance(self.aggregator, Unset):
            aggregator = UNSET
        else:
            aggregator = self.aggregator

        order_tx_hash: None | str | Unset
        if isinstance(self.order_tx_hash, Unset):
            order_tx_hash = UNSET
        else:
            order_tx_hash = self.order_tx_hash

        order_output_index: int | None | Unset
        if isinstance(self.order_output_index, Unset):
            order_output_index = UNSET
        else:
            order_output_index = self.order_output_index

        order_block_time: int | None | Unset
        if isinstance(self.order_block_time, Unset):
            order_block_time = UNSET
        else:
            order_block_time = self.order_block_time

        pair: str | Unset = UNSET
        if not isinstance(self.pair, Unset):
            pair = self.pair.value

        sold_unit: None | str | Unset
        if isinstance(self.sold_unit, Unset):
            sold_unit = UNSET
        else:
            sold_unit = self.sold_unit

        sold_ticker: None | str | Unset
        if isinstance(self.sold_ticker, Unset):
            sold_ticker = UNSET
        else:
            sold_ticker = self.sold_ticker

        sold_decimals: int | None | Unset
        if isinstance(self.sold_decimals, Unset):
            sold_decimals = UNSET
        else:
            sold_decimals = self.sold_decimals

        sold_amount_raw: None | str | Unset
        if isinstance(self.sold_amount_raw, Unset):
            sold_amount_raw = UNSET
        else:
            sold_amount_raw = self.sold_amount_raw

        sold_amount: None | str | Unset
        if isinstance(self.sold_amount, Unset):
            sold_amount = UNSET
        else:
            sold_amount = self.sold_amount

        placement_tx_hashes: list[str] | None | Unset
        if isinstance(self.placement_tx_hashes, Unset):
            placement_tx_hashes = UNSET
        elif isinstance(self.placement_tx_hashes, list):
            placement_tx_hashes = self.placement_tx_hashes

        else:
            placement_tx_hashes = self.placement_tx_hashes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if slot is not UNSET:
            field_dict["slot"] = slot
        if side is not UNSET:
            field_dict["side"] = side
        if unit is not UNSET:
            field_dict["unit"] = unit
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if token_amount_raw is not UNSET:
            field_dict["tokenAmountRaw"] = token_amount_raw
        if token_amount is not UNSET:
            field_dict["tokenAmount"] = token_amount
        if ada_amount_lovelace is not UNSET:
            field_dict["adaAmountLovelace"] = ada_amount_lovelace
        if price_ada is not UNSET:
            field_dict["priceAda"] = price_ada
        if market_price_ada is not UNSET:
            field_dict["marketPriceAda"] = market_price_ada
        if status is not UNSET:
            field_dict["status"] = status
        if kind is not UNSET:
            field_dict["kind"] = kind
        if venues is not UNSET:
            field_dict["venues"] = venues
        if aggregator is not UNSET:
            field_dict["aggregator"] = aggregator
        if order_tx_hash is not UNSET:
            field_dict["orderTxHash"] = order_tx_hash
        if order_output_index is not UNSET:
            field_dict["orderOutputIndex"] = order_output_index
        if order_block_time is not UNSET:
            field_dict["orderBlockTime"] = order_block_time
        if pair is not UNSET:
            field_dict["pair"] = pair
        if sold_unit is not UNSET:
            field_dict["soldUnit"] = sold_unit
        if sold_ticker is not UNSET:
            field_dict["soldTicker"] = sold_ticker
        if sold_decimals is not UNSET:
            field_dict["soldDecimals"] = sold_decimals
        if sold_amount_raw is not UNSET:
            field_dict["soldAmountRaw"] = sold_amount_raw
        if sold_amount is not UNSET:
            field_dict["soldAmount"] = sold_amount
        if placement_tx_hashes is not UNSET:
            field_dict["placementTxHashes"] = placement_tx_hashes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        _side = d.pop("side", UNSET)
        side: MarketDataWalletTradeSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = MarketDataWalletTradeSide(_side)

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        def _parse_ticker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticker = _parse_ticker(d.pop("ticker", UNSET))

        def _parse_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decimals = _parse_decimals(d.pop("decimals", UNSET))

        def _parse_token_amount_raw(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_amount_raw = _parse_token_amount_raw(d.pop("tokenAmountRaw", UNSET))

        def _parse_token_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_amount = _parse_token_amount(d.pop("tokenAmount", UNSET))

        def _parse_ada_amount_lovelace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ada_amount_lovelace = _parse_ada_amount_lovelace(d.pop("adaAmountLovelace", UNSET))

        def _parse_price_ada(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_ada = _parse_price_ada(d.pop("priceAda", UNSET))

        def _parse_market_price_ada(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        market_price_ada = _parse_market_price_ada(d.pop("marketPriceAda", UNSET))

        _status = d.pop("status", UNSET)
        status: MarketDataWalletTradeStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = MarketDataWalletTradeStatus(_status)

        _kind = d.pop("kind", UNSET)
        kind: MarketDataWalletTradeKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = MarketDataWalletTradeKind(_kind)

        def _parse_venues(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                venues_type_0 = cast(list[str], data)

                return venues_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        venues = _parse_venues(d.pop("venues", UNSET))

        def _parse_aggregator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aggregator = _parse_aggregator(d.pop("aggregator", UNSET))

        def _parse_order_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_tx_hash = _parse_order_tx_hash(d.pop("orderTxHash", UNSET))

        def _parse_order_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_output_index = _parse_order_output_index(d.pop("orderOutputIndex", UNSET))

        def _parse_order_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_block_time = _parse_order_block_time(d.pop("orderBlockTime", UNSET))

        _pair = d.pop("pair", UNSET)
        pair: MarketDataWalletTradePair | Unset
        if isinstance(_pair, Unset):
            pair = UNSET
        else:
            pair = MarketDataWalletTradePair(_pair)

        def _parse_sold_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sold_unit = _parse_sold_unit(d.pop("soldUnit", UNSET))

        def _parse_sold_ticker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sold_ticker = _parse_sold_ticker(d.pop("soldTicker", UNSET))

        def _parse_sold_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sold_decimals = _parse_sold_decimals(d.pop("soldDecimals", UNSET))

        def _parse_sold_amount_raw(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sold_amount_raw = _parse_sold_amount_raw(d.pop("soldAmountRaw", UNSET))

        def _parse_sold_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sold_amount = _parse_sold_amount(d.pop("soldAmount", UNSET))

        def _parse_placement_tx_hashes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                placement_tx_hashes_type_0 = cast(list[str], data)

                return placement_tx_hashes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        placement_tx_hashes = _parse_placement_tx_hashes(d.pop("placementTxHashes", UNSET))

        market_data_wallet_trade = cls(
            tx_hash=tx_hash,
            block_time=block_time,
            slot=slot,
            side=side,
            unit=unit,
            ticker=ticker,
            decimals=decimals,
            token_amount_raw=token_amount_raw,
            token_amount=token_amount,
            ada_amount_lovelace=ada_amount_lovelace,
            price_ada=price_ada,
            market_price_ada=market_price_ada,
            status=status,
            kind=kind,
            venues=venues,
            aggregator=aggregator,
            order_tx_hash=order_tx_hash,
            order_output_index=order_output_index,
            order_block_time=order_block_time,
            pair=pair,
            sold_unit=sold_unit,
            sold_ticker=sold_ticker,
            sold_decimals=sold_decimals,
            sold_amount_raw=sold_amount_raw,
            sold_amount=sold_amount,
            placement_tx_hashes=placement_tx_hashes,
        )

        market_data_wallet_trade.additional_properties = d
        return market_data_wallet_trade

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
