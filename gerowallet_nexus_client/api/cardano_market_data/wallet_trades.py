from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.market_data_wallet_backfill_pending import MarketDataWalletBackfillPending
from ...models.market_data_wallet_trades_page import MarketDataWalletTradesPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    unit: str | Unset = UNSET,
    venue: str | Unset = UNSET,
    side: str | Unset = UNSET,
    include_token_to_token: bool | Unset = True,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["order"] = order

    params["from"] = from_

    params["to"] = to

    params["unit"] = unit

    params["venue"] = venue

    params["side"] = side

    params["includeTokenToToken"] = include_token_to_token

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/wallet/{stake_address}/trades".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage | None:
    if response.status_code == 200:
        response_200 = MarketDataWalletTradesPage.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = MarketDataWalletBackfillPending.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    unit: str | Unset = UNSET,
    venue: str | Unset = UNSET,
    side: str | Unset = UNSET,
    include_token_to_token: bool | Unset = True,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage]:
    """Wallet trade history

     Executed trades of one token against ADA, and token-to-token swaps, taken from the wallet's own
    flow, one row per wallet transaction. Every listed `ADA`-pair trade is one the P&L prices. The P&L
    also prices fills it finds through the swap index (for example an order fill on a DEX named under
    `ORDER_WITHOUT_USER_STAKE_ADDRESS`), which are not listed, so totals summed from this list can be
    lower than the P&L's and cannot reproduce them. Unless `includeTokenToToken=false`, the list also
    holds token-to-token swaps: rows with `pair` `TOKEN` (otherwise `ADA`) in which the wallet gave
    exactly one token for another and paid only fees in ADA, at most 10 ADA (a swap that also cost more
    ADA is not listed). Such a row's `unit` and `tokenAmount` are the token bought (`side` `BUY`),
    `soldUnit`, `soldTicker`, `soldDecimals`, `soldAmountRaw` and `soldAmount` the token given,
    `adaAmountLovelace` the fees, and `priceAda` is null. A `unit` filter matches either token; with
    `unit` set to the token given the row counts as a `SELL`, and without a `unit` filter it is a `BUY`,
    so `side=SELL` alone never matches it. The P&L does not price these swaps as trades. Mainnet only:
    `stakeAddress` is a lower-case `stake1...` address, checksum checked. Amounts are the wallet's own
    net flow, as strings: `priceAda` is the all-in price per whole token with fees included (per raw
    unit when `decimals` is 0 because it is unknown), `marketPriceAda` the pool-side price of the
    executed swap, on a split route that of the largest leg (null when none is indexed). `status` is
    always `EXECUTED`. `kind` is `ORDER_FILL` when the wallet's own order at a known DEX order script
    was filled (only then are the order fields set: the transaction that created the order UTxO the fill
    spent, the placement or the previous partial fill), `DIRECT_SWAP` when its own transaction swapped
    against a pool or took someone else's resting order, `LAUNCHPAD` for a bonding curve. `venues` may
    be empty. Fields with no value are sent as null. Pages are ordered by `blockTime` then `txHash`
    (`order`, default `desc`); pass `nextCursor` back as `cursor` for the next page; it is null on the
    last page. The list is computed per wallet and kept for up to 30 minutes on each server instance, so
    pages may carry different `computedAt` values; the cursor stays valid. Filters: `limit` (1 to 500,
    default 100), `from` and `to` (unix seconds, inclusive), `unit` (policy id + asset name hex),
    `venue` (a DEX name or `SOLADA`), `side` (`BUY` or `SELL`), `includeTokenToToken` (default `true`;
    `false` lists only trades against ADA); `order`, `venue` and `side` are case-insensitive. An invalid
    parameter is a 400 whose `errorCode` is `INVALID_STAKE_ADDRESS`, `INVALID_CURSOR`, `INVALID_LIMIT`,
    `UNKNOWN_VENUE`, `INVALID_PARAMETER`, or `BAD_REQUEST` for a non-numeric `limit`, `from` or `to`.
    Every response carries a `coverage` object whose `excludes` lists, by code, each kind of trade that
    is not in the list (token-to-token swaps that also cost more than 10 ADA, or all of them with
    `includeTokenToToken=false`, when `coverage.includes` lacks `TOKEN_TO_TOKEN_SWAPS`; order fills
    whose order address carries no user stake key, payouts to another stake key, multi-token
    transactions other than listed token-to-token swaps, snek.fun bonding-curve trades, direct pool
    swaps before 2025-01-01, open and cancelled orders, LP tokens). Every page carries `scan`: `mode`
    `FULL` for most wallets; for a wallet with a very large history (more than 50,000 indexed UTxOs)
    `mode` is `WINDOWED` and each page reads only the next stretch of its history, so a page can hold
    fewer rows than `limit`, even none, and still carry `nextCursor` (`scan.partial` is then true, and
    `scan.scannedTo` is the block time reached). Keep paging until `nextCursor` is null. Such a wallet's
    history from before 2025-01-01 is not fetched (`coverage` code `BEFORE_INDEX_START`), and it never
    answers 202. `GET /api/wallet/{stakeAddress}/status` says up front which kind a wallet is.

    The first call for a wallet starts fetching its full on-chain history. Until that finishes (seconds
    for most wallets, a few minutes for wallets with thousands of transactions) the answer is 202
    Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After header,
    with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        stake_address (str):
        limit (int | Unset):
        cursor (str | Unset):
        order (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        unit (str | Unset):
        venue (str | Unset):
        side (str | Unset):
        include_token_to_token (bool | Unset):  Default: True.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        limit=limit,
        cursor=cursor,
        order=order,
        from_=from_,
        to=to,
        unit=unit,
        venue=venue,
        side=side,
        include_token_to_token=include_token_to_token,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    unit: str | Unset = UNSET,
    venue: str | Unset = UNSET,
    side: str | Unset = UNSET,
    include_token_to_token: bool | Unset = True,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage | None:
    """Wallet trade history

     Executed trades of one token against ADA, and token-to-token swaps, taken from the wallet's own
    flow, one row per wallet transaction. Every listed `ADA`-pair trade is one the P&L prices. The P&L
    also prices fills it finds through the swap index (for example an order fill on a DEX named under
    `ORDER_WITHOUT_USER_STAKE_ADDRESS`), which are not listed, so totals summed from this list can be
    lower than the P&L's and cannot reproduce them. Unless `includeTokenToToken=false`, the list also
    holds token-to-token swaps: rows with `pair` `TOKEN` (otherwise `ADA`) in which the wallet gave
    exactly one token for another and paid only fees in ADA, at most 10 ADA (a swap that also cost more
    ADA is not listed). Such a row's `unit` and `tokenAmount` are the token bought (`side` `BUY`),
    `soldUnit`, `soldTicker`, `soldDecimals`, `soldAmountRaw` and `soldAmount` the token given,
    `adaAmountLovelace` the fees, and `priceAda` is null. A `unit` filter matches either token; with
    `unit` set to the token given the row counts as a `SELL`, and without a `unit` filter it is a `BUY`,
    so `side=SELL` alone never matches it. The P&L does not price these swaps as trades. Mainnet only:
    `stakeAddress` is a lower-case `stake1...` address, checksum checked. Amounts are the wallet's own
    net flow, as strings: `priceAda` is the all-in price per whole token with fees included (per raw
    unit when `decimals` is 0 because it is unknown), `marketPriceAda` the pool-side price of the
    executed swap, on a split route that of the largest leg (null when none is indexed). `status` is
    always `EXECUTED`. `kind` is `ORDER_FILL` when the wallet's own order at a known DEX order script
    was filled (only then are the order fields set: the transaction that created the order UTxO the fill
    spent, the placement or the previous partial fill), `DIRECT_SWAP` when its own transaction swapped
    against a pool or took someone else's resting order, `LAUNCHPAD` for a bonding curve. `venues` may
    be empty. Fields with no value are sent as null. Pages are ordered by `blockTime` then `txHash`
    (`order`, default `desc`); pass `nextCursor` back as `cursor` for the next page; it is null on the
    last page. The list is computed per wallet and kept for up to 30 minutes on each server instance, so
    pages may carry different `computedAt` values; the cursor stays valid. Filters: `limit` (1 to 500,
    default 100), `from` and `to` (unix seconds, inclusive), `unit` (policy id + asset name hex),
    `venue` (a DEX name or `SOLADA`), `side` (`BUY` or `SELL`), `includeTokenToToken` (default `true`;
    `false` lists only trades against ADA); `order`, `venue` and `side` are case-insensitive. An invalid
    parameter is a 400 whose `errorCode` is `INVALID_STAKE_ADDRESS`, `INVALID_CURSOR`, `INVALID_LIMIT`,
    `UNKNOWN_VENUE`, `INVALID_PARAMETER`, or `BAD_REQUEST` for a non-numeric `limit`, `from` or `to`.
    Every response carries a `coverage` object whose `excludes` lists, by code, each kind of trade that
    is not in the list (token-to-token swaps that also cost more than 10 ADA, or all of them with
    `includeTokenToToken=false`, when `coverage.includes` lacks `TOKEN_TO_TOKEN_SWAPS`; order fills
    whose order address carries no user stake key, payouts to another stake key, multi-token
    transactions other than listed token-to-token swaps, snek.fun bonding-curve trades, direct pool
    swaps before 2025-01-01, open and cancelled orders, LP tokens). Every page carries `scan`: `mode`
    `FULL` for most wallets; for a wallet with a very large history (more than 50,000 indexed UTxOs)
    `mode` is `WINDOWED` and each page reads only the next stretch of its history, so a page can hold
    fewer rows than `limit`, even none, and still carry `nextCursor` (`scan.partial` is then true, and
    `scan.scannedTo` is the block time reached). Keep paging until `nextCursor` is null. Such a wallet's
    history from before 2025-01-01 is not fetched (`coverage` code `BEFORE_INDEX_START`), and it never
    answers 202. `GET /api/wallet/{stakeAddress}/status` says up front which kind a wallet is.

    The first call for a wallet starts fetching its full on-chain history. Until that finishes (seconds
    for most wallets, a few minutes for wallets with thousands of transactions) the answer is 202
    Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After header,
    with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        stake_address (str):
        limit (int | Unset):
        cursor (str | Unset):
        order (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        unit (str | Unset):
        venue (str | Unset):
        side (str | Unset):
        include_token_to_token (bool | Unset):  Default: True.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        limit=limit,
        cursor=cursor,
        order=order,
        from_=from_,
        to=to,
        unit=unit,
        venue=venue,
        side=side,
        include_token_to_token=include_token_to_token,
        network=network,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    unit: str | Unset = UNSET,
    venue: str | Unset = UNSET,
    side: str | Unset = UNSET,
    include_token_to_token: bool | Unset = True,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage]:
    """Wallet trade history

     Executed trades of one token against ADA, and token-to-token swaps, taken from the wallet's own
    flow, one row per wallet transaction. Every listed `ADA`-pair trade is one the P&L prices. The P&L
    also prices fills it finds through the swap index (for example an order fill on a DEX named under
    `ORDER_WITHOUT_USER_STAKE_ADDRESS`), which are not listed, so totals summed from this list can be
    lower than the P&L's and cannot reproduce them. Unless `includeTokenToToken=false`, the list also
    holds token-to-token swaps: rows with `pair` `TOKEN` (otherwise `ADA`) in which the wallet gave
    exactly one token for another and paid only fees in ADA, at most 10 ADA (a swap that also cost more
    ADA is not listed). Such a row's `unit` and `tokenAmount` are the token bought (`side` `BUY`),
    `soldUnit`, `soldTicker`, `soldDecimals`, `soldAmountRaw` and `soldAmount` the token given,
    `adaAmountLovelace` the fees, and `priceAda` is null. A `unit` filter matches either token; with
    `unit` set to the token given the row counts as a `SELL`, and without a `unit` filter it is a `BUY`,
    so `side=SELL` alone never matches it. The P&L does not price these swaps as trades. Mainnet only:
    `stakeAddress` is a lower-case `stake1...` address, checksum checked. Amounts are the wallet's own
    net flow, as strings: `priceAda` is the all-in price per whole token with fees included (per raw
    unit when `decimals` is 0 because it is unknown), `marketPriceAda` the pool-side price of the
    executed swap, on a split route that of the largest leg (null when none is indexed). `status` is
    always `EXECUTED`. `kind` is `ORDER_FILL` when the wallet's own order at a known DEX order script
    was filled (only then are the order fields set: the transaction that created the order UTxO the fill
    spent, the placement or the previous partial fill), `DIRECT_SWAP` when its own transaction swapped
    against a pool or took someone else's resting order, `LAUNCHPAD` for a bonding curve. `venues` may
    be empty. Fields with no value are sent as null. Pages are ordered by `blockTime` then `txHash`
    (`order`, default `desc`); pass `nextCursor` back as `cursor` for the next page; it is null on the
    last page. The list is computed per wallet and kept for up to 30 minutes on each server instance, so
    pages may carry different `computedAt` values; the cursor stays valid. Filters: `limit` (1 to 500,
    default 100), `from` and `to` (unix seconds, inclusive), `unit` (policy id + asset name hex),
    `venue` (a DEX name or `SOLADA`), `side` (`BUY` or `SELL`), `includeTokenToToken` (default `true`;
    `false` lists only trades against ADA); `order`, `venue` and `side` are case-insensitive. An invalid
    parameter is a 400 whose `errorCode` is `INVALID_STAKE_ADDRESS`, `INVALID_CURSOR`, `INVALID_LIMIT`,
    `UNKNOWN_VENUE`, `INVALID_PARAMETER`, or `BAD_REQUEST` for a non-numeric `limit`, `from` or `to`.
    Every response carries a `coverage` object whose `excludes` lists, by code, each kind of trade that
    is not in the list (token-to-token swaps that also cost more than 10 ADA, or all of them with
    `includeTokenToToken=false`, when `coverage.includes` lacks `TOKEN_TO_TOKEN_SWAPS`; order fills
    whose order address carries no user stake key, payouts to another stake key, multi-token
    transactions other than listed token-to-token swaps, snek.fun bonding-curve trades, direct pool
    swaps before 2025-01-01, open and cancelled orders, LP tokens). Every page carries `scan`: `mode`
    `FULL` for most wallets; for a wallet with a very large history (more than 50,000 indexed UTxOs)
    `mode` is `WINDOWED` and each page reads only the next stretch of its history, so a page can hold
    fewer rows than `limit`, even none, and still carry `nextCursor` (`scan.partial` is then true, and
    `scan.scannedTo` is the block time reached). Keep paging until `nextCursor` is null. Such a wallet's
    history from before 2025-01-01 is not fetched (`coverage` code `BEFORE_INDEX_START`), and it never
    answers 202. `GET /api/wallet/{stakeAddress}/status` says up front which kind a wallet is.

    The first call for a wallet starts fetching its full on-chain history. Until that finishes (seconds
    for most wallets, a few minutes for wallets with thousands of transactions) the answer is 202
    Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After header,
    with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        stake_address (str):
        limit (int | Unset):
        cursor (str | Unset):
        order (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        unit (str | Unset):
        venue (str | Unset):
        side (str | Unset):
        include_token_to_token (bool | Unset):  Default: True.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        limit=limit,
        cursor=cursor,
        order=order,
        from_=from_,
        to=to,
        unit=unit,
        venue=venue,
        side=side,
        include_token_to_token=include_token_to_token,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    unit: str | Unset = UNSET,
    venue: str | Unset = UNSET,
    side: str | Unset = UNSET,
    include_token_to_token: bool | Unset = True,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage | None:
    """Wallet trade history

     Executed trades of one token against ADA, and token-to-token swaps, taken from the wallet's own
    flow, one row per wallet transaction. Every listed `ADA`-pair trade is one the P&L prices. The P&L
    also prices fills it finds through the swap index (for example an order fill on a DEX named under
    `ORDER_WITHOUT_USER_STAKE_ADDRESS`), which are not listed, so totals summed from this list can be
    lower than the P&L's and cannot reproduce them. Unless `includeTokenToToken=false`, the list also
    holds token-to-token swaps: rows with `pair` `TOKEN` (otherwise `ADA`) in which the wallet gave
    exactly one token for another and paid only fees in ADA, at most 10 ADA (a swap that also cost more
    ADA is not listed). Such a row's `unit` and `tokenAmount` are the token bought (`side` `BUY`),
    `soldUnit`, `soldTicker`, `soldDecimals`, `soldAmountRaw` and `soldAmount` the token given,
    `adaAmountLovelace` the fees, and `priceAda` is null. A `unit` filter matches either token; with
    `unit` set to the token given the row counts as a `SELL`, and without a `unit` filter it is a `BUY`,
    so `side=SELL` alone never matches it. The P&L does not price these swaps as trades. Mainnet only:
    `stakeAddress` is a lower-case `stake1...` address, checksum checked. Amounts are the wallet's own
    net flow, as strings: `priceAda` is the all-in price per whole token with fees included (per raw
    unit when `decimals` is 0 because it is unknown), `marketPriceAda` the pool-side price of the
    executed swap, on a split route that of the largest leg (null when none is indexed). `status` is
    always `EXECUTED`. `kind` is `ORDER_FILL` when the wallet's own order at a known DEX order script
    was filled (only then are the order fields set: the transaction that created the order UTxO the fill
    spent, the placement or the previous partial fill), `DIRECT_SWAP` when its own transaction swapped
    against a pool or took someone else's resting order, `LAUNCHPAD` for a bonding curve. `venues` may
    be empty. Fields with no value are sent as null. Pages are ordered by `blockTime` then `txHash`
    (`order`, default `desc`); pass `nextCursor` back as `cursor` for the next page; it is null on the
    last page. The list is computed per wallet and kept for up to 30 minutes on each server instance, so
    pages may carry different `computedAt` values; the cursor stays valid. Filters: `limit` (1 to 500,
    default 100), `from` and `to` (unix seconds, inclusive), `unit` (policy id + asset name hex),
    `venue` (a DEX name or `SOLADA`), `side` (`BUY` or `SELL`), `includeTokenToToken` (default `true`;
    `false` lists only trades against ADA); `order`, `venue` and `side` are case-insensitive. An invalid
    parameter is a 400 whose `errorCode` is `INVALID_STAKE_ADDRESS`, `INVALID_CURSOR`, `INVALID_LIMIT`,
    `UNKNOWN_VENUE`, `INVALID_PARAMETER`, or `BAD_REQUEST` for a non-numeric `limit`, `from` or `to`.
    Every response carries a `coverage` object whose `excludes` lists, by code, each kind of trade that
    is not in the list (token-to-token swaps that also cost more than 10 ADA, or all of them with
    `includeTokenToToken=false`, when `coverage.includes` lacks `TOKEN_TO_TOKEN_SWAPS`; order fills
    whose order address carries no user stake key, payouts to another stake key, multi-token
    transactions other than listed token-to-token swaps, snek.fun bonding-curve trades, direct pool
    swaps before 2025-01-01, open and cancelled orders, LP tokens). Every page carries `scan`: `mode`
    `FULL` for most wallets; for a wallet with a very large history (more than 50,000 indexed UTxOs)
    `mode` is `WINDOWED` and each page reads only the next stretch of its history, so a page can hold
    fewer rows than `limit`, even none, and still carry `nextCursor` (`scan.partial` is then true, and
    `scan.scannedTo` is the block time reached). Keep paging until `nextCursor` is null. Such a wallet's
    history from before 2025-01-01 is not fetched (`coverage` code `BEFORE_INDEX_START`), and it never
    answers 202. `GET /api/wallet/{stakeAddress}/status` says up front which kind a wallet is.

    The first call for a wallet starts fetching its full on-chain history. Until that finishes (seconds
    for most wallets, a few minutes for wallets with thousands of transactions) the answer is 202
    Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After header,
    with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        stake_address (str):
        limit (int | Unset):
        cursor (str | Unset):
        order (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        unit (str | Unset):
        venue (str | Unset):
        side (str | Unset):
        include_token_to_token (bool | Unset):  Default: True.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletTradesPage
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            limit=limit,
            cursor=cursor,
            order=order,
            from_=from_,
            to=to,
            unit=unit,
            venue=venue,
            side=side,
            include_token_to_token=include_token_to_token,
            network=network,
        )
    ).parsed
