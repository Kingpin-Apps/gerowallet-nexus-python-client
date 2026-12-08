from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.market_data_wallet_backfill_pending import MarketDataWalletBackfillPending
from ...models.market_data_wallet_snapshot import MarketDataWalletSnapshot
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    resolution: str | Unset = "1D",
    ada_only: bool | Unset = True,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["resolution"] = resolution

    params["adaOnly"] = ada_only

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/wallet/{stake_address}/history".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataWalletSnapshot.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 202:
        response_202 = MarketDataWalletBackfillPending.from_dict(response.json())

        return response_202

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
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot]]:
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
    resolution: str | Unset = "1D",
    ada_only: bool | Unset = True,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot]]:
    """Wallet value over time

     The first call for a wallet starts fetching its full on-chain history. Until that finishes (seconds
    for most wallets, a few minutes for wallets with thousands of transactions) the answer is 202
    Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After header,
    with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        stake_address (str):
        resolution (str | Unset):  Default: '1D'.
        ada_only (bool | Unset):  Default: True.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot]]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        resolution=resolution,
        ada_only=ada_only,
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
    resolution: str | Unset = "1D",
    ada_only: bool | Unset = True,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot] | None:
    """Wallet value over time

     The first call for a wallet starts fetching its full on-chain history. Until that finishes (seconds
    for most wallets, a few minutes for wallets with thousands of transactions) the answer is 202
    Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After header,
    with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        stake_address (str):
        resolution (str | Unset):  Default: '1D'.
        ada_only (bool | Unset):  Default: True.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot]
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        resolution=resolution,
        ada_only=ada_only,
        network=network,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    resolution: str | Unset = "1D",
    ada_only: bool | Unset = True,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot]]:
    """Wallet value over time

     The first call for a wallet starts fetching its full on-chain history. Until that finishes (seconds
    for most wallets, a few minutes for wallets with thousands of transactions) the answer is 202
    Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After header,
    with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        stake_address (str):
        resolution (str | Unset):  Default: '1D'.
        ada_only (bool | Unset):  Default: True.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot]]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        resolution=resolution,
        ada_only=ada_only,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    resolution: str | Unset = "1D",
    ada_only: bool | Unset = True,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot] | None:
    """Wallet value over time

     The first call for a wallet starts fetching its full on-chain history. Until that finishes (seconds
    for most wallets, a few minutes for wallets with thousands of transactions) the answer is 202
    Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After header,
    with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        stake_address (str):
        resolution (str | Unset):  Default: '1D'.
        ada_only (bool | Unset):  Default: True.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataWalletBackfillPending | list[MarketDataWalletSnapshot]
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            resolution=resolution,
            ada_only=ada_only,
            network=network,
        )
    ).parsed
