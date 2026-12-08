from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.market_data_multi_wallet_pnl_request import MarketDataMultiWalletPnlRequest
from ...models.market_data_wallet_backfill_pending import MarketDataWalletBackfillPending
from ...models.market_data_wallet_pnl_summary import MarketDataWalletPnlSummary
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: MarketDataMultiWalletPnlRequest,
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["method"] = method

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/wallet/pnl",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary | None:
    if response.status_code == 200:
        response_200 = MarketDataWalletPnlSummary.from_dict(response.json())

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
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MarketDataMultiWalletPnlRequest,
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary]:
    """Multi-wallet P&L

     Answers 202 with a PENDING body until every listed wallet's history is indexed. `method` chooses
    which buys each sale is matched to for the realized P&L: `AVERAGE` (the pooled average cost of what
    is held at the sale; the default), `FIFO` (oldest buys first), `LIFO` (newest first) or `HIFO`
    (dearest first), case-insensitive; the response names it in `costBasisMethod`. Any other value is a
    400. The first call for a wallet starts fetching its full on-chain history. Until that finishes
    (seconds for most wallets, a few minutes for wallets with thousands of transactions) the answer is
    202 Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After
    header, with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        method (str | Unset):
        network (str | Unset):
        body (MarketDataMultiWalletPnlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary]
    """

    kwargs = _get_kwargs(
        body=body,
        method=method,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: MarketDataMultiWalletPnlRequest,
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary | None:
    """Multi-wallet P&L

     Answers 202 with a PENDING body until every listed wallet's history is indexed. `method` chooses
    which buys each sale is matched to for the realized P&L: `AVERAGE` (the pooled average cost of what
    is held at the sale; the default), `FIFO` (oldest buys first), `LIFO` (newest first) or `HIFO`
    (dearest first), case-insensitive; the response names it in `costBasisMethod`. Any other value is a
    400. The first call for a wallet starts fetching its full on-chain history. Until that finishes
    (seconds for most wallets, a few minutes for wallets with thousands of transactions) the answer is
    202 Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After
    header, with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        method (str | Unset):
        network (str | Unset):
        body (MarketDataMultiWalletPnlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary
    """

    return sync_detailed(
        client=client,
        body=body,
        method=method,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MarketDataMultiWalletPnlRequest,
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary]:
    """Multi-wallet P&L

     Answers 202 with a PENDING body until every listed wallet's history is indexed. `method` chooses
    which buys each sale is matched to for the realized P&L: `AVERAGE` (the pooled average cost of what
    is held at the sale; the default), `FIFO` (oldest buys first), `LIFO` (newest first) or `HIFO`
    (dearest first), case-insensitive; the response names it in `costBasisMethod`. Any other value is a
    400. The first call for a wallet starts fetching its full on-chain history. Until that finishes
    (seconds for most wallets, a few minutes for wallets with thousands of transactions) the answer is
    202 Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After
    header, with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        method (str | Unset):
        network (str | Unset):
        body (MarketDataMultiWalletPnlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary]
    """

    kwargs = _get_kwargs(
        body=body,
        method=method,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: MarketDataMultiWalletPnlRequest,
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary | None:
    """Multi-wallet P&L

     Answers 202 with a PENDING body until every listed wallet's history is indexed. `method` chooses
    which buys each sale is matched to for the realized P&L: `AVERAGE` (the pooled average cost of what
    is held at the sale; the default), `FIFO` (oldest buys first), `LIFO` (newest first) or `HIFO`
    (dearest first), case-insensitive; the response names it in `costBasisMethod`. Any other value is a
    400. The first call for a wallet starts fetching its full on-chain history. Until that finishes
    (seconds for most wallets, a few minutes for wallets with thousands of transactions) the answer is
    202 Accepted with a PENDING body (each wallet's state and retryAfterSeconds) and a Retry-After
    header, with no P&L or history numbers. Call again after Retry-After seconds.

    Args:
        method (str | Unset):
        network (str | Unset):
        body (MarketDataMultiWalletPnlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataWalletBackfillPending | MarketDataWalletPnlSummary
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            method=method,
            network=network,
        )
    ).parsed
