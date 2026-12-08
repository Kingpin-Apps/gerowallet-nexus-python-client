from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_loss_harvest_report import MarketDataLossHarvestReport
from ...models.market_data_wallet_backfill_pending import MarketDataWalletBackfillPending
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["method"] = method

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/wallet/{stake_address}/loss-harvest".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketDataLossHarvestReport | MarketDataWalletBackfillPending | None:
    if response.status_code == 200:
        response_200 = MarketDataLossHarvestReport.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = MarketDataWalletBackfillPending.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataLossHarvestReport | MarketDataWalletBackfillPending]:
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
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> Response[MarketDataLossHarvestReport | MarketDataWalletBackfillPending]:
    """Wallet loss-harvest preview

     The bought lots the wallet still holds below their cost at today's price, per token, biggest loss
    first: `quantityAtLoss`, its cost, the paper loss (`unrealizedLossAda`), the losing lots
    (`lotsAtLoss`, with `acquiredAt` except under `AVERAGE`) and `realizedIfSoldAda`, the realized P&L a
    sale of that quantity now would book under the method, since a sale does not always take the losing
    lots first (under `HIFO` it does). Read from the wallet P&L of the same method, so it shares its
    202, 422 and 503 answers. A preview, not tax advice: no wash-sale, same-day or 30-day rule is
    applied. `method` chooses which buys each sale is matched to for the realized P&L: `AVERAGE` (the
    pooled average cost of what is held at the sale; the default), `FIFO` (oldest buys first), `LIFO`
    (newest first) or `HIFO` (dearest first), case-insensitive; the response names it in
    `costBasisMethod`. Any other value is a 400. The first call for a wallet starts fetching its full
    on-chain history. Until that finishes (seconds for most wallets, a few minutes for wallets with
    thousands of transactions) the answer is 202 Accepted with a PENDING body (each wallet's state and
    retryAfterSeconds) and a Retry-After header, with no P&L or history numbers. Call again after Retry-
    After seconds.

    Args:
        stake_address (str):
        method (str | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataLossHarvestReport | MarketDataWalletBackfillPending]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        method=method,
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
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> MarketDataLossHarvestReport | MarketDataWalletBackfillPending | None:
    """Wallet loss-harvest preview

     The bought lots the wallet still holds below their cost at today's price, per token, biggest loss
    first: `quantityAtLoss`, its cost, the paper loss (`unrealizedLossAda`), the losing lots
    (`lotsAtLoss`, with `acquiredAt` except under `AVERAGE`) and `realizedIfSoldAda`, the realized P&L a
    sale of that quantity now would book under the method, since a sale does not always take the losing
    lots first (under `HIFO` it does). Read from the wallet P&L of the same method, so it shares its
    202, 422 and 503 answers. A preview, not tax advice: no wash-sale, same-day or 30-day rule is
    applied. `method` chooses which buys each sale is matched to for the realized P&L: `AVERAGE` (the
    pooled average cost of what is held at the sale; the default), `FIFO` (oldest buys first), `LIFO`
    (newest first) or `HIFO` (dearest first), case-insensitive; the response names it in
    `costBasisMethod`. Any other value is a 400. The first call for a wallet starts fetching its full
    on-chain history. Until that finishes (seconds for most wallets, a few minutes for wallets with
    thousands of transactions) the answer is 202 Accepted with a PENDING body (each wallet's state and
    retryAfterSeconds) and a Retry-After header, with no P&L or history numbers. Call again after Retry-
    After seconds.

    Args:
        stake_address (str):
        method (str | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataLossHarvestReport | MarketDataWalletBackfillPending
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        method=method,
        network=network,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> Response[MarketDataLossHarvestReport | MarketDataWalletBackfillPending]:
    """Wallet loss-harvest preview

     The bought lots the wallet still holds below their cost at today's price, per token, biggest loss
    first: `quantityAtLoss`, its cost, the paper loss (`unrealizedLossAda`), the losing lots
    (`lotsAtLoss`, with `acquiredAt` except under `AVERAGE`) and `realizedIfSoldAda`, the realized P&L a
    sale of that quantity now would book under the method, since a sale does not always take the losing
    lots first (under `HIFO` it does). Read from the wallet P&L of the same method, so it shares its
    202, 422 and 503 answers. A preview, not tax advice: no wash-sale, same-day or 30-day rule is
    applied. `method` chooses which buys each sale is matched to for the realized P&L: `AVERAGE` (the
    pooled average cost of what is held at the sale; the default), `FIFO` (oldest buys first), `LIFO`
    (newest first) or `HIFO` (dearest first), case-insensitive; the response names it in
    `costBasisMethod`. Any other value is a 400. The first call for a wallet starts fetching its full
    on-chain history. Until that finishes (seconds for most wallets, a few minutes for wallets with
    thousands of transactions) the answer is 202 Accepted with a PENDING body (each wallet's state and
    retryAfterSeconds) and a Retry-After header, with no P&L or history numbers. Call again after Retry-
    After seconds.

    Args:
        stake_address (str):
        method (str | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataLossHarvestReport | MarketDataWalletBackfillPending]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        method=method,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    method: str | Unset = UNSET,
    network: str | Unset = UNSET,
) -> MarketDataLossHarvestReport | MarketDataWalletBackfillPending | None:
    """Wallet loss-harvest preview

     The bought lots the wallet still holds below their cost at today's price, per token, biggest loss
    first: `quantityAtLoss`, its cost, the paper loss (`unrealizedLossAda`), the losing lots
    (`lotsAtLoss`, with `acquiredAt` except under `AVERAGE`) and `realizedIfSoldAda`, the realized P&L a
    sale of that quantity now would book under the method, since a sale does not always take the losing
    lots first (under `HIFO` it does). Read from the wallet P&L of the same method, so it shares its
    202, 422 and 503 answers. A preview, not tax advice: no wash-sale, same-day or 30-day rule is
    applied. `method` chooses which buys each sale is matched to for the realized P&L: `AVERAGE` (the
    pooled average cost of what is held at the sale; the default), `FIFO` (oldest buys first), `LIFO`
    (newest first) or `HIFO` (dearest first), case-insensitive; the response names it in
    `costBasisMethod`. Any other value is a 400. The first call for a wallet starts fetching its full
    on-chain history. Until that finishes (seconds for most wallets, a few minutes for wallets with
    thousands of transactions) the answer is 202 Accepted with a PENDING body (each wallet's state and
    retryAfterSeconds) and a Retry-After header, with no P&L or history numbers. Call again after Retry-
    After seconds.

    Args:
        stake_address (str):
        method (str | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataLossHarvestReport | MarketDataWalletBackfillPending
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            method=method,
            network=network,
        )
    ).parsed
