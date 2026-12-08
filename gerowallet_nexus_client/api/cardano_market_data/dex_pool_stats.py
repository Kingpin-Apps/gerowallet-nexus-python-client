from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_pool_stats_report import MarketDataPoolStatsReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    window: str | Unset = "24h",
    dex: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["window"] = window

    params["dex"] = dex

    params["assetId"] = asset_id

    params["limit"] = limit

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/pools/stats",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketDataPoolStatsReport | None:
    if response.status_code == 200:
        response_200 = MarketDataPoolStatsReport.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataPoolStatsReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    dex: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> Response[MarketDataPoolStatsReport]:
    """DEX pool stats

     Liquidity pools ranked by ADA volume over window 24h (default), 7d or 30d ending now: poolId, dex,
    tokenA ('lovelace' for ADA), tokenB, tvlAda now, volumeAda, trades, feesAda (volume times the pool's
    fee for each direction, before any protocol share) and feeAprPct (feesAda annualised over tvlAda;
    null for token/token pools). Only pools with trades in the window are listed. dex and assetId
    filter; limit 1 to 200, default 50. Volume counts trades that name their pool, recorded from
    December 2026 on. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        dex (str | Unset):
        asset_id (str | Unset):
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataPoolStatsReport]
    """

    kwargs = _get_kwargs(
        window=window,
        dex=dex,
        asset_id=asset_id,
        limit=limit,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    dex: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> MarketDataPoolStatsReport | None:
    """DEX pool stats

     Liquidity pools ranked by ADA volume over window 24h (default), 7d or 30d ending now: poolId, dex,
    tokenA ('lovelace' for ADA), tokenB, tvlAda now, volumeAda, trades, feesAda (volume times the pool's
    fee for each direction, before any protocol share) and feeAprPct (feesAda annualised over tvlAda;
    null for token/token pools). Only pools with trades in the window are listed. dex and assetId
    filter; limit 1 to 200, default 50. Volume counts trades that name their pool, recorded from
    December 2026 on. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        dex (str | Unset):
        asset_id (str | Unset):
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataPoolStatsReport
    """

    return sync_detailed(
        client=client,
        window=window,
        dex=dex,
        asset_id=asset_id,
        limit=limit,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    dex: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> Response[MarketDataPoolStatsReport]:
    """DEX pool stats

     Liquidity pools ranked by ADA volume over window 24h (default), 7d or 30d ending now: poolId, dex,
    tokenA ('lovelace' for ADA), tokenB, tvlAda now, volumeAda, trades, feesAda (volume times the pool's
    fee for each direction, before any protocol share) and feeAprPct (feesAda annualised over tvlAda;
    null for token/token pools). Only pools with trades in the window are listed. dex and assetId
    filter; limit 1 to 200, default 50. Volume counts trades that name their pool, recorded from
    December 2026 on. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        dex (str | Unset):
        asset_id (str | Unset):
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataPoolStatsReport]
    """

    kwargs = _get_kwargs(
        window=window,
        dex=dex,
        asset_id=asset_id,
        limit=limit,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    dex: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> MarketDataPoolStatsReport | None:
    """DEX pool stats

     Liquidity pools ranked by ADA volume over window 24h (default), 7d or 30d ending now: poolId, dex,
    tokenA ('lovelace' for ADA), tokenB, tvlAda now, volumeAda, trades, feesAda (volume times the pool's
    fee for each direction, before any protocol share) and feeAprPct (feesAda annualised over tvlAda;
    null for token/token pools). Only pools with trades in the window are listed. dex and assetId
    filter; limit 1 to 200, default 50. Volume counts trades that name their pool, recorded from
    December 2026 on. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        dex (str | Unset):
        asset_id (str | Unset):
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataPoolStatsReport
    """

    return (
        await asyncio_detailed(
            client=client,
            window=window,
            dex=dex,
            asset_id=asset_id,
            limit=limit,
            network=network,
        )
    ).parsed
