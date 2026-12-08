from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.market_data_wallet_status import MarketDataWalletStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/wallet/{stake_address}/status".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MarketDataWalletStatus | None:
    if response.status_code == 200:
        response_200 = MarketDataWalletStatus.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | MarketDataWalletStatus]:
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
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataWalletStatus]:
    """Wallet status

     What the wallet endpoints will answer for this wallet right now, without starting any of their work.
    Call it first to decide which views to show. `sizeClass` is `STANDARD` or `LARGE` (more than 50,000
    indexed UTxOs). `indexedUtxos` is `{"exact": n}` for a STANDARD wallet and `{"atLeast": n}` for a
    LARGE one. `features` gives `holdings`, `trades`, `pnl` and `history` each as `AVAILABLE` (answers
    now; a first trades, history or P&L call can still answer 202 while older history is fetched),
    `PREPARING` (answers 202 until older history is fetched) or `NOT_AVAILABLE` (answers 422
    `WALLET_TOO_LARGE`). A LARGE wallet gets trades page by page and 422 from holdings, history and P&L.
    `backfill` is where the wallet's older history stands: `COMPLETE`, `IN_PROGRESS`, `FAILED`,
    `NOT_STARTED` (the first trades, history or P&L call starts it), `DISABLED` or `NOT_APPLICABLE` (a
    LARGE wallet). `message` is a sentence you can show as is. Mainnet only: an invalid `stakeAddress`
    is a 400 with `errorCode` `INVALID_STAKE_ADDRESS`.

    Args:
        stake_address (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataWalletStatus]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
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
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataWalletStatus | None:
    """Wallet status

     What the wallet endpoints will answer for this wallet right now, without starting any of their work.
    Call it first to decide which views to show. `sizeClass` is `STANDARD` or `LARGE` (more than 50,000
    indexed UTxOs). `indexedUtxos` is `{"exact": n}` for a STANDARD wallet and `{"atLeast": n}` for a
    LARGE one. `features` gives `holdings`, `trades`, `pnl` and `history` each as `AVAILABLE` (answers
    now; a first trades, history or P&L call can still answer 202 while older history is fetched),
    `PREPARING` (answers 202 until older history is fetched) or `NOT_AVAILABLE` (answers 422
    `WALLET_TOO_LARGE`). A LARGE wallet gets trades page by page and 422 from holdings, history and P&L.
    `backfill` is where the wallet's older history stands: `COMPLETE`, `IN_PROGRESS`, `FAILED`,
    `NOT_STARTED` (the first trades, history or P&L call starts it), `DISABLED` or `NOT_APPLICABLE` (a
    LARGE wallet). `message` is a sentence you can show as is. Mainnet only: an invalid `stakeAddress`
    is a 400 with `errorCode` `INVALID_STAKE_ADDRESS`.

    Args:
        stake_address (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataWalletStatus
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataWalletStatus]:
    """Wallet status

     What the wallet endpoints will answer for this wallet right now, without starting any of their work.
    Call it first to decide which views to show. `sizeClass` is `STANDARD` or `LARGE` (more than 50,000
    indexed UTxOs). `indexedUtxos` is `{"exact": n}` for a STANDARD wallet and `{"atLeast": n}` for a
    LARGE one. `features` gives `holdings`, `trades`, `pnl` and `history` each as `AVAILABLE` (answers
    now; a first trades, history or P&L call can still answer 202 while older history is fetched),
    `PREPARING` (answers 202 until older history is fetched) or `NOT_AVAILABLE` (answers 422
    `WALLET_TOO_LARGE`). A LARGE wallet gets trades page by page and 422 from holdings, history and P&L.
    `backfill` is where the wallet's older history stands: `COMPLETE`, `IN_PROGRESS`, `FAILED`,
    `NOT_STARTED` (the first trades, history or P&L call starts it), `DISABLED` or `NOT_APPLICABLE` (a
    LARGE wallet). `message` is a sentence you can show as is. Mainnet only: an invalid `stakeAddress`
    is a 400 with `errorCode` `INVALID_STAKE_ADDRESS`.

    Args:
        stake_address (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataWalletStatus]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataWalletStatus | None:
    """Wallet status

     What the wallet endpoints will answer for this wallet right now, without starting any of their work.
    Call it first to decide which views to show. `sizeClass` is `STANDARD` or `LARGE` (more than 50,000
    indexed UTxOs). `indexedUtxos` is `{"exact": n}` for a STANDARD wallet and `{"atLeast": n}` for a
    LARGE one. `features` gives `holdings`, `trades`, `pnl` and `history` each as `AVAILABLE` (answers
    now; a first trades, history or P&L call can still answer 202 while older history is fetched),
    `PREPARING` (answers 202 until older history is fetched) or `NOT_AVAILABLE` (answers 422
    `WALLET_TOO_LARGE`). A LARGE wallet gets trades page by page and 422 from holdings, history and P&L.
    `backfill` is where the wallet's older history stands: `COMPLETE`, `IN_PROGRESS`, `FAILED`,
    `NOT_STARTED` (the first trades, history or P&L call starts it), `DISABLED` or `NOT_APPLICABLE` (a
    LARGE wallet). `message` is a sentence you can show as is. Mainnet only: an invalid `stakeAddress`
    is a 400 with `errorCode` `INVALID_STAKE_ADDRESS`.

    Args:
        stake_address (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataWalletStatus
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            network=network,
        )
    ).parsed
